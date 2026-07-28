import unittest
import sys
import os

# Agregar la carpeta src al PATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from producto import Producto
from inventario import Inventario
from venta import Venta


class TestSistemaVentas(unittest.TestCase):

    def setUp(self):
        self.inventario = Inventario()

        self.producto = Producto(
            1,
            "Mouse Logitech",
            25.99,
            10
        )

        self.inventario.agregar_producto(self.producto)

    def test_agregar_producto(self):
        producto = self.inventario.buscar_producto(1)

        self.assertIsNotNone(producto)
        self.assertEqual(producto.nombre, "Mouse Logitech")

    def test_calcular_total(self):
        venta = Venta(self.producto, 2)

        total = venta.calcular_total()

        self.assertEqual(total, 51.98)


if __name__ == "__main__":
    unittest.main()
    