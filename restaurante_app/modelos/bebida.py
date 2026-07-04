from modelos.producto import Producto # Importamos a la clase padre

class Bebida(Producto):
    def __init__(self, nombre: str, precio: float, volumen_ml: int, disponible: bool = True):
        super().__init__(nombre, precio, disponible)
        self.volumen_ml = volumen_ml  # Atributo propio

    # Sobrescribimos para aplicar Polimorfismo
    def mostrar_informacion(self):
        return f"{super().mostrar_informacion()} | Volumen: {self.volumen_ml}ml"