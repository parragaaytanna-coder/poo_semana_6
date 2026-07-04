from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

def ejecutar_sistema():
    # 1. Crear el servicio del restaurante
    mi_restaurante = Restaurante("La Sazón Amazónica")
    print("Iniciando el sistema del restaurante...\n")

    # 2. Crear instancias de Platillo
    platillo1 = Platillo(nombre="Maito de Pescado", precio=8.50, calorias=450)
    platillo2 = Platillo(nombre="Chachafruto Especial", precio=5.00, calorias=320)

    # 3. Crear instancias de Bebida 
    bebida1 = Bebida(nombre="Chicha de Chonta", precio=1.50, volumen_ml=400)
    bebida2 = Bebida(nombre="Guayusa Helada", precio=1.20, volumen_ml=500)

    print("--- Registrando Productos ---")
    # 4. Agregar los productos al restaurante
    mi_restaurante.agregar_producto(platillo1)
    mi_restaurante.agregar_producto(platillo2)
    mi_restaurante.agregar_producto(bebida1)
    mi_restaurante.agregar_producto(bebida2)

    # 5. Demostración de Encapsulación y Validación (opcional)
    # Solo para verificar que el precio no sea negativo ni igual a cero al momento de modificarlo.
    print("\n--- Probando Encapsulación y Validaciones ---")
    print(f"Precio actual del {platillo1.nombre}: ${platillo1.obtener_precio():.2f}")
    
    print("Intentando cambiar el precio a un valor negativo (-2.50)...")
    platillo1.cambiar_precio(-2.50)  # Debería mostrar el mensaje de error
    
    print("Intentando cambiar el precio a un valor correcto (9.00)...")
    platillo1.cambiar_precio(9.00)   # Debería actualizarse correctamente
    print(f"Nuevo precio del {platillo1.nombre}: ${platillo1.obtener_precio():.2f}")

    # 6. Mostrar el menú completo (Polimorfismo en acción)
    mi_restaurante.mostrar_menu()

if __name__ == "__main__":
    ejecutar_sistema()