import os
import subprocess
import sys
import unittest

from inventario import calcular_pedido, generar_reporte, inventario


# ---------------- Pruebas originales (V1.0), sin cambios ----------------
class PruebasFuncion(unittest.TestCase):
    def test_p01_deficit(self):
        self.assertEqual(calcular_pedido(4, 10), 6)

    def test_p02_excedente(self):
        self.assertEqual(calcular_pedido(12, 8), 0)

    def test_p03_igualdad(self):
        self.assertEqual(calcular_pedido(20, 20), 0)

    def test_p04_sin_existencias(self):
        self.assertEqual(calcular_pedido(0, 7), 7)

    def test_p05_deficit_una_unidad(self):
        self.assertEqual(calcular_pedido(9, 10), 1)

    def test_p06_minimo_cero(self):
        self.assertEqual(calcular_pedido(0, 0), 0)


class PruebasMatriz(unittest.TestCase):
    def test_al_menos_cinco_articulos_con_cuatro_campos(self):
        self.assertGreaterEqual(len(inventario), 5)
        for fila in inventario:
            self.assertEqual(len(fila), 4)

    def test_pedidos_esperados_por_articulo(self):
        esperados = [6, 0, 0, 7, 1, 10]
        obtenidos = [calcular_pedido(f[2], f[3]) for f in inventario]
        self.assertEqual(obtenidos, esperados)


# ---------------- Pruebas nuevas (V1.1) ----------------
class PruebasIndicadores(unittest.TestCase):
    def setUp(self):
        self.lineas, self.resumen = generar_reporte(inventario)

    def test_total_procesados(self):
        self.assertEqual(self.resumen["procesados"], 6)

    def test_por_reabastecer(self):
        self.assertEqual(self.resumen["por_reabastecer"], 4)

    def test_sin_pedido(self):
        self.assertEqual(self.resumen["sin_pedido"], 2)

    def test_total_unidades(self):
        self.assertEqual(self.resumen["unidades"], 24)


class PruebasReporte(unittest.TestCase):
    def test_correspondencia_articulo_pedido_estado(self):
        lineas, _ = generar_reporte(inventario)
        esperados = [
            ("TEC001", "Teclado", 6, "Reabastecer"),
            ("TEC002", "Monitor", 0, "Suficiente"),
            ("TEC003", "Cable HDMI", 0, "Suficiente"),
            ("TEC004", "Audifonos", 7, "Reabastecer"),
            ("TEC005", "Mouse", 1, "Reabastecer"),
            ("TEC006", "Memoria USB", 10, "Reabastecer"),
        ]
        self.assertEqual(len(lineas), len(esperados))
        for linea, (codigo, nombre, pedido, estado) in zip(lineas, esperados):
            partes = linea.split()
            self.assertEqual(partes[0], codigo)
            self.assertIn(nombre, linea)
            self.assertEqual(int(partes[-2]), pedido)
            self.assertEqual(partes[-1], estado)

    def test_fila_valida_agregada(self):
        datos = inventario + [["TEC007", "Webcam", 3, 9]]
        lineas, resumen = generar_reporte(datos)
        self.assertEqual(len(lineas), 7)
        self.assertEqual(int(lineas[-1].split()[-2]), 6)
        self.assertEqual(resumen["procesados"], 7)
        self.assertEqual(resumen["por_reabastecer"], 5)
        self.assertEqual(resumen["sin_pedido"], 2)
        self.assertEqual(resumen["unidades"], 30)
        self.assertEqual(len(inventario), 6)  # la matriz original no cambia

    def test_inventario_sin_faltantes(self):
        datos = [["A01", "Cable", 10, 5], ["A02", "Hub", 5, 5]]
        lineas, resumen = generar_reporte(datos)
        self.assertEqual(resumen["procesados"], 2)
        self.assertEqual(resumen["por_reabastecer"], 0)
        self.assertEqual(resumen["sin_pedido"], 2)
        self.assertEqual(resumen["unidades"], 0)
        for linea in lineas:
            self.assertEqual(linea.split()[-1], "Suficiente")


class PruebasEjecucionCompleta(unittest.TestCase):
    def test_programa_completo_y_presentacion(self):
        carpeta = os.path.dirname(os.path.abspath(__file__))
        entorno = dict(os.environ, PYTHONIOENCODING="utf-8")
        r = subprocess.run([sys.executable, "inventario.py"], cwd=carpeta, env=entorno,
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stderr, "")
        salida = r.stdout
        self.assertIn("REPORTE DE REABASTECIMIENTO DE INVENTARIO", salida)
        self.assertIn("Código", salida)
        self.assertIn("Estado", salida)
        for fila in inventario:
            self.assertIn(fila[0], salida)
            self.assertIn(fila[1], salida)
        self.assertRegex(salida, r"Artículos procesados\s+6\n")
        self.assertRegex(salida, r"Artículos por reabastecer\s+4\n")
        self.assertRegex(salida, r"Artículos sin necesidad de pedido\s+2\n")
        self.assertRegex(salida, r"Total de unidades por solicitar\s+24\n")


class PruebasExhaustivas(unittest.TestCase):
    def test_2601_combinaciones_0_a_50(self):
        casos = 0
        for actual in range(0, 51):
            for minimo in range(0, 51):
                esperado = minimo - actual if actual < minimo else 0
                self.assertEqual(calcular_pedido(actual, minimo), esperado,
                                 f"actual={actual}, minimo={minimo}")
                casos = casos + 1
        self.assertEqual(casos, 2601)


if __name__ == "__main__":
    unittest.main()
