from producto import Producto


class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def mostrar_productos(self):
        if len(self.productos) == 0:
            print("No existen productos registrados.")
        else:
            for producto in self.productos:
                print(producto.mostrar_informacion())

    def buscar_producto(self, id_producto):
        for producto in self.productos:
            if producto.id_producto == id_producto:
                return producto
        return None

    def actualizar_stock(self, id_producto, cantidad):
        producto = self.buscar_producto(id_producto)

        if producto is None:
            return False

        if producto.stock >= cantidad:
            producto.stock -= cantidad
            return True

        return False