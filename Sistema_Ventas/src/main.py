from producto import Producto
from inventario import Inventario
from venta import Venta

inventario = Inventario()

producto1 = Producto(1, "Laptop Lenovo", 850.50, 10)
producto2 = Producto(2, "Mouse Logitech", 25.99, 30)

inventario.agregar_producto(producto1)
inventario.agregar_producto(producto2)

print("=== PRODUCTOS DISPONIBLES ===")
inventario.mostrar_productos()

print("\n=== REALIZAR VENTA ===")

producto = inventario.buscar_producto(2)

if producto:
    cantidad = int(input("Ingrese la cantidad a vender: "))

    venta = Venta(producto, cantidad)

    if venta.registrar_venta():
        print("Venta registrada correctamente.")
        print(f"Total de la venta: ${venta.total:.2f}")
    else:
        print("Stock insuficiente.")

print("\n=== INVENTARIO ACTUALIZADO ===")
inventario.mostrar_productos()

inventario = Inventario()