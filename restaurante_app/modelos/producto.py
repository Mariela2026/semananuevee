class Producto:
    """
    Clase que representa un producto del restaurante.
    
    Atributos:
        codigo (str): Identificador único del producto
        nombre (str): Nombre del producto
        categoria (str): Categoría a la que pertenece
        precio (float): Precio del producto
    """
    
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float):
        """
        Inicializa un nuevo producto.
        
        Args:
            codigo: Identificador único del producto
            nombre: Nombre descriptivo del producto
            categoria: Categoría del producto (ej: "Bebida", "Plato Principal")
            precio: Precio en formato decimal
            
        Raises:
            ValueError: Si el código está vacío, nombre está vacío, o precio es negativo
        """
        if not codigo or not isinstance(codigo, str):
            raise ValueError("El código debe ser una cadena no vacía")
        
        if not nombre or not isinstance(nombre, str):
            raise ValueError("El nombre debe ser una cadena no vacía")
        
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        
        self.codigo: str = codigo.strip()
        self.nombre: str = nombre.strip()
        self.categoria: str = categoria.strip() if categoria else "Sin categoría"
        self.precio: float = precio
    
    def _str_(self) -> str:
        """Representación en texto del producto"""
        return f"[{self.codigo}] {self.nombre} - ${self.precio:.2f} ({self.categoria})"
    
    def _repr_(self) -> str:
        """Representación para debugging"""
        return f"Producto({self.codigo!r}, {self.nombre!r}, {self.categoria!r}, {self.precio})"
    
    def actualizar_precio(self, nuevo_precio: float) -> None:
        """
        Actualiza el precio del producto.
        
        Args:
            nuevo_precio: Nuevo precio del producto
            
        Raises:
            ValueError: Si el precio es negativo
        """
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo")
        self.precio = nuevo_precio
    
    def to_dict(self) -> dict:
        """Convierte el producto a diccionario"""
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "categoria": self.categoria,
            "precio": self.precio
        }