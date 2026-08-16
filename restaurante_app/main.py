from servicios.restaurante import Restaurante


def mostrar_encabezado():
    """Muestra el encabezado del sistema"""
    print("\n" + "="*50)
    print("         SISTEMA DE RESTAURANTE")
    print("="*50)


def mostrar_menu(restaurante: Restaurante) -> None:
    """
    Muestra el menú principal interactivo.
    
    Args:
        restaurante: Instancia del servicio Restaurante
    """
    while True:
        mostrar_encabezado()
        print("\nMENÚ PRINCIPAL\n")
        
        # Mostrar opciones usando la tupla del restaurante
        for i, opcion in enumerate(restaurante.OPCIONES_MENU, 1):
            print(f"{i}. {opcion}")
        
        print("\n" + "-"*50)
        
        try:
            opcion = input("Selecciona una opción (1-9): ").strip()
            
            if opcion == "1":
                registrar_producto(restaurante)
            elif opcion == "2":
                buscar_producto(restaurante)
            elif opcion == "3":
                actualizar_producto(restaurante)
            elif opcion == "4":
                eliminar_producto(restaurante)
            elif opcion == "5":
                listar_productos(restaurante)
            elif opcion == "6":
                registrar_usuario(restaurante)
            elif opcion == "7":
                listar_usuarios(restaurante)
            elif opcion == "8":
                mostrar_categorias(restaurante)
            elif opcion == "9":
                print("\n¡Gracias por usar el sistema! Hasta luego.\n")
                break
            else:
                print("\n❌ Opción no válida. Intenta de nuevo.\n")
                input("Presiona Enter para continuar...")
        
        except KeyboardInterrupt:
            print("\n\n⚠️  Programa interrumpido por el usuario.\n")
            break
        except Exception as e:
            print(f"\n❌ Error inesperado: {e}\n")
            input("Presiona Enter para continuar...")


def registrar_producto(restaurante: Restaurante) -> None:
    """Interfaz para registrar un nuevo producto"""
    print("\n" + "-"*50)
    print("REGISTRAR NUEVO PRODUCTO")
    print("-"*50)
    
    try:
        codigo = input("Código del producto: ").strip()
        nombre = input("Nombre del producto: ").strip()
        categoria = input("Categoría (ej: Bebida, Plato Principal): ").strip()
        
        try:
            precio = float(input("Precio del producto: $"))
        except ValueError:
            print("❌ El precio debe ser un número válido.")
            return
        
        if restaurante.registrar_producto(codigo, nombre, categoria, precio):
            print(f"\n✅ Producto '{nombre}' registrado correctamente.")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
    
    input("\nPresiona Enter para continuar...")


def buscar_producto(restaurante: Restaurante) -> None:
    """Interfaz para buscar un producto"""
    print("\n" + "-"*50)
    print("BUSCAR PRODUCTO")
    print("-"*50)
    
    try:
        codigo = input("Ingresa el código del producto a buscar: ").strip()
        producto = restaurante.buscar_producto(codigo)
        print(f"\n✅ Producto encontrado:\n   {producto}\n")
    
    except ValueError as e:
        print(f"\n❌ Error: {e}")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
    
    input("Presiona Enter para continuar...")


def actualizar_producto(restaurante: Restaurante) -> None:
    """Interfaz para actualizar datos de un producto"""
    print("\n" + "-"*50)
    print("ACTUALIZAR PRODUCTO")
    print("-"*50)
    
    try:
        codigo = input("Código del producto a actualizar: ").strip()
        
        # Verificar que existe
        producto = restaurante.buscar_producto(codigo)
        print(f"Producto actual: {producto}")
        
        print("\nDeja en blanco lo que NO deseas cambiar.\n")
        
        nuevo_nombre = input("Nuevo nombre (Enter para no cambiar): ").strip()
        nueva_categoria = input("Nueva categoría (Enter para no cambiar): ").strip()
        nuevo_precio_str = input("Nuevo precio (Enter para no cambiar): ").strip()
        
        nuevo_precio = None
        if nuevo_precio_str:
            try:
                nuevo_precio = float(nuevo_precio_str)
            except ValueError:
                print("❌ El precio debe ser un número válido.")
                return
        
        if restaurante.actualizar_producto(
            codigo,
            nombre=nuevo_nombre if nuevo_nombre else None,
            categoria=nueva_categoria if nueva_categoria else None,
            precio=nuevo_precio
        ):
            print("\n✅ Producto actualizado correctamente.")
    
    except ValueError as e:
        print(f"\n❌ Error: {e}")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
    
    input("\nPresiona Enter para continuar...")


def eliminar_producto(restaurante: Restaurante) -> None:
    """Interfaz para eliminar un producto"""
    print("\n" + "-"*50)
    print("ELIMINAR PRODUCTO")
    print("-"*50)
    
    try:
        codigo = input("Código del producto a eliminar: ").strip()
        
        # Mostrar el producto antes de eliminar
        producto = restaurante.buscar_producto(codigo)
        print(f"\nProducto a eliminar: {producto}")
        
        confirmacion = input("\n¿Estás seguro que deseas eliminar? (s/n): ").strip().lower()
        
        if confirmacion == "s":
            if restaurante.eliminar_producto(codigo):
                print("\n✅ Producto eliminado correctamente.")
        else:
            print("\n⚠️  Eliminación cancelada.")
    
    except ValueError as e:
        print(f"\n❌ Error: {e}")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
    
    input("\nPresiona Enter para continuar...")


def listar_productos(restaurante: Restaurante) -> None:
    """Interfaz para listar todos los productos"""
    print("\n" + "-"*50)
    print("LISTADO DE PRODUCTOS")
    print("-"*50)
    
    productos = restaurante.listar_productos()
    
    if not productos:
        print("\n⚠️  No hay productos registrados aún.\n")
    else:
        print(f"\nTotal de productos: {len(productos)}\n")
        for i, producto in enumerate(productos, 1):
            print(f"{i}. {producto}")
        
        # Mostrar estadísticas
        stats = restaurante.obtener_rango_precios()
        print(f"\n📊 Estadísticas de Precios:")
        print(f"   • Mínimo: ${stats['minimo']:.2f}")
        print(f"   • Máximo: ${stats['maximo']:.2f}")
        print(f"   • Promedio: ${stats['promedio']:.2f}\n")
    
    input("Presiona Enter para continuar...")


def registrar_usuario(restaurante: Restaurante) -> None:
    """Interfaz para registrar un nuevo usuario"""
    print("\n" + "-"*50)
    print("REGISTRAR NUEVO USUARIO")
    print("-"*50)
    
    try:
        identificacion = input("Identificación del usuario: ").strip()
        nombre = input("Nombre completo: ").strip()
        correo = input("Correo electrónico: ").strip()
        
        if restaurante.registrar_usuario(identificacion, nombre, correo):
            print(f"\n✅ Usuario '{nombre}' registrado correctamente.")
    
    except ValueError as e:
        print(f"\n❌ Error: {e}")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
    
    input("\nPresiona Enter para continuar...")


def listar_usuarios(restaurante: Restaurante) -> None:
    """Interfaz para listar todos los usuarios"""
    print("\n" + "-"*50)
    print("LISTADO DE USUARIOS")
    print("-"*50)
    
    usuarios = restaurante.listar_usuarios()
    
    if not usuarios:
        print("\n⚠️  No hay usuarios registrados aún.\n")
    else:
        print(f"\nTotal de usuarios: {len(usuarios)}\n")
        for i, usuario in enumerate(usuarios, 1):
            print(f"{i}. {usuario}")
        print()
    
    input("Presiona Enter para continuar...")


def mostrar_categorias(restaurante: Restaurante) -> None:
    """Interfaz para mostrar las categorías disponibles (usando SET)"""
    print("\n" + "-"*50)
    print("CATEGORÍAS DE PRODUCTOS")
    print("-"*50)
    
    categorias = restaurante.obtener_categorias()
    
    if not categorias:
        print("\n⚠️  No hay categorías registradas aún.\n")
    else:
        print(f"\nCategorías únicas registradas ({len(categorias)}):\n")
        for i, categoria in enumerate(sorted(categorias), 1):
            productos_categoria = restaurante.obtener_productos_por_categoria(categoria)
            print(f"{i}. {categoria} ({len(productos_categoria)} productos)")
            
            if productos_categoria:
                for producto in productos_categoria:
                    print(f"   • {producto.nombre} - ${producto.precio:.2f}")
        print()
    
    input("Presiona Enter para continuar...")


def main():
    """Función principal que inicia el programa"""
    # Crear instancia del restaurante
    restaurante = Restaurante()
    
    # Datos de ejemplo para facilitar pruebas
    try:
        restaurante.registrar_producto("P001", "Café", "Bebida", 2.50)
        restaurante.registrar_producto("P002", "Jugo Natural", "Bebida", 3.00)
        restaurante.registrar_producto("P003", "Sándwich Clásico", "Plato Principal", 6.50)
        restaurante.registrar_producto("P004", "Ensalada", "Entrada", 4.00)
        
        restaurante.registrar_usuario("V12345678", "Juan Pérez", "juan@example.com")
        restaurante.registrar_usuario("V87654321", "María García", "maria@example.com")
    except ValueError:
        pass  # Los datos de ejemplo pueden no insertarse si se ejecuta varias veces
    
    # Mostrar menú interactivo
    mostrar_menu(restaurante)


if __name__ == "__main__":
    main()