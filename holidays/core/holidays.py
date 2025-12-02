from datetime import date
from typing import Optional
from .base import CountryHolidays
from .registry import CountryRegistry


class Holidays:
    """
    Clase principal para verificar y obtener información sobre días festivos.
    
    Soporta múltiples países y proporciona una interfaz unificada para trabajar
    con festivos de diferentes países.
    
    Ejemplo:
        >>> holidays = Holidays("CO")
        >>> if holidays.is_holiday():
        ...     print(holidays.get_holiday_name())
    """
    
    def __init__(self, country: str = "CO", date: Optional[date] = None):
        """
        Inicializa la instancia de Holidays.
        
        Args:
            country: Código del país (ISO 3166-1 alpha-2). Por defecto "CO" (Colombia).
            date: Fecha de referencia (opcional). Si no se proporciona, se usa la fecha actual.
        
        Raises:
            ValueError: Si el país no está disponible.
        """
        self._country_code = country.upper()
        country_class = CountryRegistry.get(self._country_code)
        self._country_instance: CountryHolidays = country_class(date)
    
    @property
    def country(self) -> str:
        """
        Código del país actual.
        
        Returns:
            Código del país (ISO 3166-1 alpha-2).
        """
        return self._country_code
    
    @property
    def country_name(self) -> str:
        """
        Nombre del país actual.
        
        Returns:
            Nombre completo del país.
        """
        return self._country_instance.country_name
    
    def is_holiday(self, date: Optional[date] = None) -> bool:
        """
        Verifica si una fecha es festivo.
        
        Args:
            date: Fecha a verificar. Si no se proporciona, usa la fecha de referencia.
        
        Returns:
            True si la fecha es festivo, False en caso contrario.
        """
        return self._country_instance.is_holiday(date)
    
    def get_holiday_name(self, date: Optional[date] = None) -> Optional[str]:
        """
        Obtiene el nombre del festivo de una fecha.
        
        Args:
            date: Fecha a verificar. Si no se proporciona, usa la fecha de referencia.
        
        Returns:
            Nombre del festivo o None si no es festivo.
        """
        return self._country_instance.get_holiday_name(date)
    
    def get_all_holidays(self, year: int):
        """
        Obtiene todos los festivos de un año.
        
        Args:
            year: Año para el cual obtener los festivos.
        
        Returns:
            Diccionario con tuplas (mes, día) como clave y nombre del festivo como valor.
        """
        return self._country_instance.get_all_holidays(year)
    
    @staticmethod
    def get_available_countries():
        """
        Obtiene la lista de países disponibles.
        
        Returns:
            Diccionario con código de país como clave y nombre como valor.
        """
        return CountryRegistry.get_all()
    
    @staticmethod
    def register_country(country_code: str, country_class: type):
        """
        Registra un país en el sistema.
        
        Args:
            country_code: Código del país (ISO 3166-1 alpha-2).
            country_class: Clase que implementa CountryHolidays.
        """
        CountryRegistry.register(country_code, country_class)

