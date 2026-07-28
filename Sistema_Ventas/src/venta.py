class Venta:
    def __init__(self, producto, cantidad):
        self.producto = producto
        self.cantidad = cantidad
        self.total = 0

    def calcular_total(self):
        self.total = self.producto.precio * self.cantidad
        return self.total

    def registrar_venta(self):
        if self.producto.stock >= self.cantidad:
            self.producto.stock -= self.cantidad
            self.calcular_total()
            return True
        else:
            return False