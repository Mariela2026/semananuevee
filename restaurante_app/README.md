# Sistema de Restaurante - restaurant_app

*Autor:* Mariela Stefania García Villacis  
*Universidad:* Universidad Experimental del Táchira (UEA)  
*Asignatura:* Programación Orientada a Objetos  
*Semana:* 9

---

## 📋 Descripción del Sistema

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

#### 📝 *LISTA* - lista_productos y lista_usuarios
```python
self.lista_productos: list = []
self.lista_usuarios: list = []

