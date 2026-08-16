from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    """
    Clase que representa el servicio del restaurante.
    Administra colecciones de productos y usuarios.
    
    Utiliza:
        - lista: para almacenar productos y usuarios (dinámico)
        - tupla: para opciones disponibles del menú (inmutable)
        - diccionario: para relación clave (código) -> función
        - conjunto: para obtener categorías únicas sin duplicados
    """
    
    # Tupla con las opciones disponibles del menú (información estable)
    OPCIONES_MENU: tuple = (
        "Registrar producto",
        "Buscar producto",
        "Actualizar producto",
        "Eliminar producto",
        "Listar productos",
        "Registrar usuario",
        "Listar usuarios",
        "Mostrar categorías",
        "Salir"
    )
    
    def __init__(self):
        """Inicializa un nuevo restaurante con listas vacías"""
        self.lista_productos: list = []  # Lista dinámica de productos
        self.lista_usuarios: list = []   # Lista dinámica de usuarios
    
    # ============= OPERACIONES CON PRODUCTOS =============
    
    def registrar_producto(self, codigo: str, nombre: str, categoria: str, precio: float) -> bool:
        """
        Registra un nuevo producto en el sistema.
        
        Args:
            codigo: Código único del producto
            nombre: Nombre del producto
            categoria: Categoría del producto
            precio: Precio del producto
            
        Returns:
            True si se registró, False si el código ya existe
            
        Raises:
            ValueError: Si los datos son inválidos
        """
        # Validar que el código no exista
        if self._codigo_existe(codigo):
            raise ValueError(f"El código {codigo} ya está registrado")
        
        # Crear y agregar el producto
        producto = Producto(codigo, nombre, categoria, precio)
        self.lista_productos.append(producto)
        return True
    
    def buscar_producto(self, codigo: str) -> Producto:
        """
        Busca un producto por código.
        
        Args:
            codigo: Código del producto a buscar
            
        Returns:
            El objeto Producto si existe
            
        Raises:
            ValueError: Si el producto no existe
        """
        for producto in self.lista_productos:
            if producto.codigo == codigo.strip():
                return producto
        
        raise ValueError(f"Producto con código {codigo} no encontrado")
    
    def actualizar_producto(self, codigo: str, nombre: str = None, 
                           categoria: str = None, precio: float = None) -> bool:
        """
        Actualiza los datos de un producto.
        
        Args:
            codigo: Código del producto a actualizar
            nombre: Nuevo nombre (opcional)
            categoria: Nueva categoría (opcional)
            precio: Nuevo precio (opcional)
            
        Returns:
            True si se actualizó correctamente
            
        Raises:
            ValueError: Si el producto no existe o datos son inválidos
        """
        producto = self.buscar_producto(codigo)
        
        if nombre is not None:
            if not nombre.strip():
                raise ValueError("El nombre no puede estar vacío")
            producto.nombre = nombre.strip()
        
        if categoria is not None:
            if categoria.strip():
                producto.categoria = categoria.strip()
        
        if precio is not None:
            if precio < 0:
                raise ValueError("El precio no puede ser negativo")
            producto.precio = precio
        
        return True
    
    def eliminar_producto(self, codigo: str) -> bool:
        """
        Elimina un producto del sistema.
        
        Args:
            codigo: Código del producto a eliminar
            
        Returns:
            True si se eliminó correctamente
            
        Raises:
            ValueError: Si el producto no existe
        """
        for i, producto in enumerate(self.lista_productos):
            if producto.codigo == codigo.strip():
                self.lista_productos.pop(i)
                return True
        
        raise ValueError(f"Producto con código {codigo} no encontrado")
    
    def listar_productos(self) -> list:
        """
        Devuelve la lista completa de productos.
        
        Returns:
            Lista de productos registrados
        """
        return self.lista_productos.copy()  # Devuelve copia para evitar modificaciones externas
    
    def _codigo_existe(self, codigo: str) -> bool:
        """
        Verifica si un código de producto ya existe.
        Método privado para validación interna.
        
        Args:
            codigo: Código a verificar
            
        Returns:
            True si existe, False en caso contrario
        """
        for producto in self.lista_productos:
            if producto.codigo == codigo.strip():
                return True
        return False
    
    # ============= OPERACIONES CON USUARIOS =============
    
    def registrar_usuario(self, identificacion: str, nombre: str, correo: str) -> bool:
        """
        Registra un nuevo usuario en el sistema.
        
        Args:
            identificacion: Identificación única del usuario
            nombre: Nombre del usuario
            correo: Correo del usuario
            
        Returns:
            True si se registró correctamente
            
        Raises:
            ValueError: Si la identificación ya existe o datos son inválidos
        """
        # Validar que la identificación no exista
        if self._identificacion_existe(identificacion):
            raise ValueError(f"La identificación {identificacion} ya está registrada")
        
        # Crear y agregar el usuario
        usuario = Usuario(identificacion, nombre, correo)
        self.lista_usuarios.append(usuario)
        return True
    
    def buscar_usuario(self, identificacion: str) -> Usuario:
        """
        Busca un usuario por identificación.
        
        Args:
            identificacion: Identificación del usuario
            
        Returns:
            El objeto Usuario si existe
            
        Raises:
            ValueError: Si el usuario no existe
        """
        for usuario in self.lista_usuarios:
            if usuario.identificacion == identificacion.strip():
                return usuario
        
        raise ValueError(f"Usuario con identificación {identificacion} no encontrado")
    
    def listar_usuarios(self) -> list:
        """
        Devuelve la lista completa de usuarios.
        
        Returns:
            Lista de usuarios registrados
        """
        return self.lista_usuarios.copy()
    
    def _identificacion_existe(self, identificacion: str) -> bool:
        """
        Verifica si una identificación de usuario ya existe.
        Método privado para validación interna.
        
        Args:
            identificacion: Identificación a verificar
            
        Returns:
            True si existe, False en caso contrario
        """
        for usuario in self.lista_usuarios:
            if usuario.identificacion == identificacion.strip():
                return True
        return False
    
    # ============= ANÁLISIS DE DATOS =============
    
    def obtener_categorias(self) -> set:
        """
        Obtiene un conjunto con todas las categorías únicas de productos.
        Utiliza SET para eliminar duplicados automáticamente.
        
        Returns:
            Conjunto (set) con las categorías únicas
        """
        categorias = set()  # Conjunto para almacenar categorías únicas
        for producto in self.lista_productos:
            categorias.add(producto.categoria)
        return categorias
    
    def obtener_rango_precios(self) -> dict:
        """
        Calcula el rango de precios de los productos.
        Utiliza DICCIONARIO para retornar información clave-valor.
        
        Returns:
            Diccionario con precios mínimo, máximo y promedio
        """
        if not self.lista_productos:
            return {"minimo": 0, "maximo": 0, "promedio": 0}
        
        precios = [p.precio for p in self.lista_productos]
        
        rango_precios = {
            "minimo": min(precios),
            "maximo": max(precios),
            "promedio": sum(precios) / len(precios)
        }
        return rango_precios
    
    def obtener_productos_por_categoria(self, categoria: str) -> list:
        """
        Obtiene todos los productos de una categoría específica.
        
        Args:
            categoria: Categoría a filtrar
            
        Returns:
            Lista de productos de esa categoría
        """
        return [p for p in self.lista_productos if p.categoria.lower() == categoria.lower()]
    
    def estado_sistema(self) -> dict:
        """
        Retorna un diccionario con información del estado del sistema.
        Utiliza DICCIONARIO para información estructurada.
        
        Returns:
            Diccionario con conteos y estadísticas
        """
        return {
            "total_productos": len(self.lista_productos),
            "total_usuarios": len(self.lista_usuarios),
            "categorias": len(self.obtener_categorias()),
            "rango_precios": self.obtener_rango_precios()
        }