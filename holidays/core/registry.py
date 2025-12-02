from typing import Dict, Type
from .base import CountryHolidays


class CountryRegistry:
    """
    Registro centralizado de países disponibles.
    
    Esta clase gestiona el registro y acceso a las implementaciones
    de festivos para diferentes países.
    """
    
    _countries: Dict[str, Type[CountryHolidays]] = {}
    
    @classmethod
    def register(cls, country_code: str, country_class: Type[CountryHolidays]) -> None:
        """
        Registra un país en el sistema.
        
        Args:
            country_code: Código del país (ISO 3166-1 alpha-2).
            country_class: Clase que implementa CountryHolidays.
        
        Raises:
            ValueError: Si el código del país no es válido.
        """
        if not country_code or len(country_code) != 2:
            raise ValueError(
                f"Código de país inválido: '{country_code}'. "
                "Debe ser un código ISO 3166-1 alpha-2 de 2 caracteres."
            )
        
        cls._countries[country_code.upper()] = country_class
    
    @classmethod
    def get(cls, country_code: str) -> Type[CountryHolidays]:
        """
        Obtiene la clase de un país registrado.
        
        Args:
            country_code: Código del país (ISO 3166-1 alpha-2).
        
        Returns:
            Clase que implementa CountryHolidays para el país especificado.
        
        Raises:
            ValueError: Si el país no está registrado.
        """
        country_code = country_code.upper()
        if country_code not in cls._countries:
            available = ", ".join(sorted(cls._countries.keys()))
            raise ValueError(
                f"País '{country_code}' no está disponible. "
                f"Países disponibles: {available}"
            )
        
        return cls._countries[country_code]
    
    @classmethod
    def is_registered(cls, country_code: str) -> bool:
        """
        Verifica si un país está registrado.
        
        Args:
            country_code: Código del país (ISO 3166-1 alpha-2).
        
        Returns:
            True si el país está registrado, False en caso contrario.
        """
        return country_code.upper() in cls._countries
    
    @classmethod
    def get_all(cls) -> Dict[str, str]:
        """
        Obtiene la lista de todos los países registrados con sus nombres.
        
        Returns:
            Diccionario con código de país como clave y nombre como valor.
        """
        result = {}
        for code, country_class in cls._countries.items():
            try:
                # Crear una instancia temporal para obtener el nombre
                instance = country_class()
                result[code] = instance.country_name
            except Exception:
                # Si hay algún error, usar el código como nombre
                result[code] = code
        
        return result
    
    @classmethod
    def get_count(cls) -> int:
        """
        Obtiene el número de países registrados.
        
        Returns:
            Número de países registrados.
        """
        return len(cls._countries)
    
    @classmethod
    def clear(cls) -> None:
        """
        Limpia el registro de países.
        
        Nota: Este método está principalmente para testing.
        """
        cls._countries.clear()

