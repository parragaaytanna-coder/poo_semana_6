from modelos.producto import Producto  # Importamos a la clase padre

class Platillo(Producto):  # Indicamos que hereda de la clase padre (Producto)
    def __init__(self, nombre: str, precio: float, calorias: int, disponible: bool = True):
        super().__init__(nombre, precio, disponible)  # Llamamos al constructor del padre
        self.calorias = calorias  # Atributo propio

    # Sobrescribimos para aplicar Polimorfismo
    def mostrar_informacion(self):
        # Reutilizamos el texto del padre y añadimos lo propio de Platillo
        return f"{super().mostrar_informacion()} | Calorías: {self.calorias} kcal"