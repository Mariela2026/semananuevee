class Usuario:
    """
    Clase que representa un usuario registrado en el sistema.
    
    Atributos:
        identificacion (str): Número de identificación único del usuario
        nombre (str): Nombre completo del usuario
        correo (str): Correo electrónico del usuario
    """
    
    def __init__(self, identificacion: str, nombre: str, correo: str):
        """
        Inicializa un nuevo usuario.
        
        Args:
            identificacion: Identificación única del usuario
            nombre: Nombre completo del usuario
            correo: Correo electrónico del usuario
            
        Raises:
            ValueError: Si algún parámetro está vacío o es inválido
        """
        if not identificacion or not isinstance(identificacion, str):
            raise ValueError("La identificación debe ser una cadena no vacía")
        
        if not nombre or not isinstance(nombre, str):
            raise ValueError("El nombre debe ser una cadena no vacía")
        
        if not correo or not isinstance(correo, str):
            raise ValueError("El correo debe ser una cadena no vacía")
        
        if "@" not in correo:
            raise ValueError("El correo debe tener un formato válido (contener @)")
        
        self.identificacion: str = identificacion.strip()
        self.nombre: str = nombre.strip()
        self.correo: str = correo.strip()
    
    def _str_(self) -> str:
        """Representación en texto del usuario"""
        return f"[{self.identificacion}] {self.nombre} - {self.correo}"
    
    def _repr_(self) -> str:
        """Representación para debugging"""
        return f"Usuario({self.identificacion!r}, {self.nombre!r}, {self.correo!r})"
    
    def actualizar_correo(self, nuevo_correo: str) -> None:
        """
        Actualiza el correo del usuario.
        
        Args:
            nuevo_correo: Nuevo correo electrónico
            
        Raises:
            ValueError: Si el correo no tiene formato válido
        """
        if not nuevo_correo or "@" not in nuevo_correo:
            raise ValueError("El correo debe tener un formato válido")
        self.correo = nuevo_correo.strip()
    
    def to_dict(self) -> dict:
        """Convierte el usuario a diccionario"""
        return {
            "identificacion": self.identificacion,
            "nombre": self.nombre,
            "correo": self.correo
        }