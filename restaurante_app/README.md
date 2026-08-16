# Sistema de Restaurante - restaurant_app

*Autor:* Mariela Stefania García Villacis  
*Universidad:* Universidad Estatal Amazónica (UEA)  
*Asignatura:* Programación Orientada a Objetos  
*Semana:* 9

---

## Descripción del Sistema

Sistema de administración básica de productos y usuarios de un restaurante. Este proyecto implementa un modelo de gestión que permite registrar, buscar, actualizar, eliminar y listar productos; así como registrar y listar usuarios. El sistema demuestra el uso funcional y justificado de *listas, tuplas, diccionarios y conjuntos* para resolver necesidades concretas.

---

## Estructura del Proyecto

restaurant_app/
│
├── modelos/
│   ├── init.py
│   ├── producto.py         # Clase Producto
│   └── usuario.py          # Clase Usuario
│
├── servicios/
│   ├── init.py
│   └── restaurante.py      # Clase Restaurante (servicio principal)
│
├── main.py                 # Punto de entrada del programa
├── README.md               # Este archivo

## Componentes Principales

### 1. *Clase Producto* (modelos/producto.py)
Representa un producto del restaurante con atributos:
- codigo: Identificador único
- nombre: Nombre descriptivo
- categoria: Categoría del producto
- precio: Precio en formato decimal

*Responsabilidades:*
- Validar datos al crear/modificar un producto
- Proporcionar métodos para actualizar el precio
- Convertir a diccionario para facilitar manejo de datos

### 2. *Clase Usuario* (modelos/usuario.py)
Representa una persona registrada en el sistema con atributos:
- identificacion: Identificación única
- nombre: Nombre completo
- correo: Correo electrónico

*Responsabilidades:*
- Validar datos al crear/modificar un usuario
- Validar formato de correo electrónico
- Proporcionar métodos para actualizar información

### 3. *Clase Restaurante* (servicios/restaurante.py)
Servicio encargado de administrar las colecciones y operaciones del sistema.

*Estructuras de Datos Utilizadas:*

#### *LISTA* - lista_productos y lista_usuarios
```python
self.lista_productos: list = []
self.lista_usuarios: list = []

## Importancia de las Estructuras de Datos

Este proyecto demuestra por qué es *fundamental elegir la estructura de datos correcta:*

1. *LISTA*: Cuando necesitas elementos modificables...
2. *TUPLA*: Cuando los datos son inmutables...
3. *DICCIONARIO*: Cuando necesitas relaciones clave → valor...
4. *CONJUNTO*: Cuando necesitas elementos únicos sin duplicados...

---

## Reflexión Final

Seleccionar la estructura de datos más apropiada contribuye a mejorar tanto el funcionamiento como la legibilidad del código. Las listas brindan adaptabilidad para datos que cambian; las tuplas aseguran que no se modifiquen; los diccionarios mejoran la localización rápida a través de pares clave-valor; y los conjuntos facilitan el proceso de obtención de elementos únicos, emplean la estructura adecuada para prevenir razonamientos innecesarios y potencia la eficacia del sistema.
