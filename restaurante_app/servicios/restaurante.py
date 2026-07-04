from modelos.producto import Producto

class Restaurante:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.__lista_productos = []  # Lista interna para almacenar los productos

    def agregar_producto(self, producto: Producto):
        #Agrega cualquier objeto que herede de Producto a la lista.
        self.__lista_productos.append(producto)
        print(f" {producto.nombre} agregado al menú exitosamente.")

    def mostrar_menu(self):
        #Demuestra POLIMORFISMO al ejecutar 'mostrar_informacion
        print(f"\n--- MENÚ DEL RESTAURANTE: {self.nombre.upper()} ---")
        if not self.__lista_productos:
            print("El menú está vacío por ahora.")
            return
        
        for producto in self.__lista_productos:
            # Aquí ocurre el polimorfismo: Python sabe automáticamente si llamar
            # al 'mostrar_informacion' de Platillo o de Bebida en tiempo de ejecución.
            print(producto.mostrar_informacion())