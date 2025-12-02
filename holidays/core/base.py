from datetime import date
from typing import Optional, Dict, Tuple
from abc import ABC, abstractmethod


class CountryHolidays(ABC):
    """
    Clase base abstracta para implementar el cálculo de festivos de un país.
    
    Cada país debe implementar esta clase para definir sus propios festivos
    y reglas específicas.
    """
    
    def __init__(self, date: Optional[date] = None):
        """
        Inicializa la instancia.
        
        Args:
            date: Fecha de referencia (opcional). Si no se proporciona, se usa la fecha actual.
        """
        from datetime import datetime
        self._reference_date = date or datetime.now().date()
    
    @abstractmethod
    def is_holiday(self, date: Optional[date] = None) -> bool:
        """
        Verifica si una fecha es festivo.
        
        Args:
            date: Fecha a verificar. Si no se proporciona, usa la fecha de referencia.
        
        Returns:
            True si la fecha es festivo, False en caso contrario.
        """
        pass
    
    @abstractmethod
    def get_holiday_name(self, date: Optional[date] = None) -> Optional[str]:
        """
        Obtiene el nombre del festivo de una fecha.
        
        Args:
            date: Fecha a verificar. Si no se proporciona, usa la fecha de referencia.
        
        Returns:
            Nombre del festivo o None si no es festivo.
        """
        pass
    
    @abstractmethod
    def get_all_holidays(self, year: int) -> Dict[Tuple[int, int], str]:
        """
        Obtiene todos los festivos de un año.
        
        Args:
            year: Año para el cual obtener los festivos.
        
        Returns:
            Diccionario con tuplas (mes, día) como clave y nombre del festivo como valor.
        """
        pass
    
    @property
    @abstractmethod
    def country_code(self) -> str:
        """
        Código del país (ISO 3166-1 alpha-2).
        
        Returns:
            Código de dos letras del país (ej: "CO", "MX", "US").
        """
        pass
    
    @property
    @abstractmethod
    def country_name(self) -> str:
        """
        Nombre del país.
        
        Returns:
            Nombre completo del país (ej: "Colombia", "México", "United States").
        """
        pass

