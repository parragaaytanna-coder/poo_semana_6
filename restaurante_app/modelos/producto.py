class Producto:
    def __init__(self, nombre: str, precio: float, disponible: bool = True):
        self.nombre = nombre
        self.__precio = precio  # Atributo encapsulado
        self.disponible = disponible

    def obtener_precio(self):
        return self.__precio

    def cambiar_precio(self, nuevo_precio: float):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("Error: El precio debe ser mayor a cero.")

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "Agotado"
        return f"Producto: {self.nombre} | Precio: ${self.__precio:.2f} | Estado: {estado}"