"""Pruebas del motor: python -m unittest discover -s tests (desde starter-nexo-concilia)."""

import pathlib
import sys
import unittest
from decimal import Decimal

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from app.engine import ErrorFormato, conciliar, leer_csv  # noqa: E402

BANCO = """fecha,descripcion,referencia,monto
2026-02-03,Transferencia recibida,REF-1,1500.00
2026-02-05,Pago proveedor,,-320.50
2026-02-06,Comision bancaria,BK-1,-4.50
2026-02-10,Cobro factura,REF-9,200.00
"""
LIBRO = """fecha;comprobante;concepto;referencia;monto
01/02/2026;COMP-1;Cobro cliente;REF-1;1500,00
04/02/2026;COMP-2;Pago a proveedor;X-77;-320,50
09/02/2026;COMP-3;Ingreso por ventas;REF-9;210,00
12/02/2026;COMP-4;Cheque en transito;CH-1;-800,00
"""


class MotorTest(unittest.TestCase):
    def setUp(self):
        self.r = conciliar(leer_csv(BANCO, "banco"), leer_csv(LIBRO, "libro"))

    def test_referencia_y_monto_fecha(self):
        reglas = sorted(c["regla"] for c in self.r.conciliados)
        self.assertEqual(reglas, ["monto+fecha", "referencia"])

    def test_diferencia_de_monto(self):
        self.assertEqual(len(self.r.diferencias_monto), 1)
        self.assertEqual(self.r.diferencias_monto[0]["diferencia"], "-10.00")

    def test_pendientes(self):
        self.assertEqual([x["referencia"] for x in self.r.solo_banco], ["BK-1"])
        self.assertEqual([x["referencia"] for x in self.r.solo_libro], ["CH-1"])
        self.assertEqual(self.r.resumen["porcentaje_conciliado"], 50.0)

    def test_formatos_de_monto(self):
        movs = leer_csv("fecha,referencia,monto\n2026-01-01,A,\"1.234,56\"\n2026-01-01,B,$2500\n", "banco")
        self.assertEqual([m.monto for m in movs], [Decimal("1234.56"), Decimal("2500.00")])

    def test_columnas_faltantes(self):
        with self.assertRaises(ErrorFormato):
            leer_csv("fecha,monto\n2026-01-01,5\n", "banco")

    def test_tolerancia(self):
        r = conciliar(leer_csv(BANCO, "banco"), leer_csv(LIBRO, "libro"), tolerancia_dias=0)
        self.assertEqual(len(r.conciliados), 1)


if __name__ == "__main__":
    unittest.main()
