# Sistema de Gestión de Restaurante (restaurante_app)

**Estudiante:** Aytanna Scarleth Párraga Lobato  
**Asignatura:** Programación Orientada a Objetos  
**Institución:** Universidad Estatal Amazónica  

---

## Descripción del Sistema
Este proyecto es un sistema modular en Python diseñado para administrar los productos de un restaurante. Permite gestionar de manera organizada tanto platillos como bebidas, aplicando los principios fundamentales de la Programación Orientada a Objetos (POO).

## Estructura del Proyecto
El proyecto respeta la organización modular obligatoria:

```text
Repositorio GitHub/
├── restaurante_app/
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── producto.py
│   │   ├── platillo.py
│   │   └── bebida.py
│   ├── servicios/
│   │   ├── __init__.py
│   │   └── restaurante.py
│   └── main.py
└── README.md
Principios de POO Aplicados
1. Herencia
Se estableció una jerarquía lógica donde la clase padre es Producto (definida en producto.py), la cual agrupa los atributos comunes como nombre, precio y disponible. Las clases hijas Platillo y Bebida heredan de esta clase base utilizando la función super() para reutilizar su constructor, añadiendo además sus propios atributos específicos (calorias y volumen_ml, respectivamente).

2. Encapsulación y Validación
El atributo __precio en la clase Producto se ha protegido utilizando doble guion bajo para evitar modificaciones directas externas. Para interactuar de forma segura con él, se implementaron los métodos de acceso:

obtener_precio()

cambiar_precio(nuevo_precio): Este último incluye una validación que impide registrar valores negativos o iguales a cero, protegiendo la integridad de los datos.

3. Polimorfismo
El polimorfismo se demuestra mediante la sobrescritura del método mostrar_informacion() en las clases hijas. Al almacenar objetos de tipo Platillo y Bebida en una lista única dentro de la clase de servicio Restaurante, el método mostrar_menu() recorre la lista y ejecuta dinámicamente el comportamiento correspondiente a cada tipo de objeto en tiempo de ejecución.

Reflexión sobre la POO Modular
La organización modular en combinación con los principios de la POO permite construir software escalable, limpio y fácil de mantener. Al separar las responsabilidades en capas (modelos para los datos y servicios para la lógica del negocio), el código se vuelve altamente reutilizable. Si en el futuro el restaurante necesita agregar un nuevo tipo de producto (por ejemplo, combos o postres), solo bastará con crear un nuevo modelo que herede de Producto sin alterar el funcionamiento del servicio existente.