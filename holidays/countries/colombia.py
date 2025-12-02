from datetime import date
from typing import Optional, Dict, Tuple

from ..core.base import CountryHolidays
from ..services.holiday_service import HolidayService


class ColombiaHolidays(CountryHolidays):
    """
    Clase para verificar y obtener información sobre días festivos en Colombia.
    
    Soporta festivos fijos, móviles (Ley Emiliani) y festivos basados en Pascua.
    Todos los domingos son reconocidos como días festivos.
    """
    
    # Festivos fijos de Colombia
    FIXED_HOLIDAYS: Dict[Tuple[int, int], str] = {
        (1, 1): "Año Nuevo",
        (5, 1): "Día del Trabajo",
        (7, 20): "Día de la Independencia",
        (8, 7): "Batalla de Boyacá",
        (12, 8): "Inmaculada Concepción",
        (12, 25): "Navidad",
    }
    
    # Festivos móviles originales (antes de aplicar Ley Emiliani)
    MOVABLE_HOLIDAYS_ORIGINAL: Dict[Tuple[int, int], str] = {
        (1, 6): "Epifanía",
        (3, 19): "San José",
        (6, 29): "San Pedro y San Pablo",
        (8, 15): "Asunción de la Virgen",
        (10, 12): "Día de la Raza",
        (11, 1): "Todos los Santos",
        (11, 11): "Independencia de Cartagena",
    }
    
    # Festivos basados en Pascua (offset desde Pascua)
    EASTER_BASED_HOLIDAYS: Dict[str, int] = {
        "Jueves Santo": -3,
        "Viernes Santo": -2,
        "Ascensión del Señor": 43,
        "Corpus Christi": 64,
        "Sagrado Corazón": 71,
    }
    
    @property
    def country_code(self) -> str:
        """Código del país (ISO 3166-1 alpha-2)."""
        return "CO"
    
    @property
    def country_name(self) -> str:
        """Nombre del país."""
        return "Colombia"
    
    def is_holiday(self, date: Optional[date] = None) -> bool:
        """
        Verifica si una fecha es festivo.
        
        Args:
            date: Fecha a verificar. Si no se proporciona, usa la fecha de referencia.
        
        Returns:
            True si la fecha es festivo, False en caso contrario.
        """
        check_date = date or self._reference_date
        
        # Verificar si es domingo
        if HolidayService.check_sunday(check_date):
            return True
        
        # Verificar festivos fijos
        if HolidayService.check_fixed_holiday(check_date, self.FIXED_HOLIDAYS):
            return True
        
        # Verificar festivos móviles (Ley Emiliani)
        movable_holidays = self._get_movable_holidays(check_date.year)
        if HolidayService.check_movable_holiday(check_date, movable_holidays):
            return True
        
        # Verificar festivos basados en Pascua
        easter_holidays = self._get_easter_based_holidays(check_date.year)
        if HolidayService.check_movable_holiday(check_date, easter_holidays):
            return True
        
        return False
    
    def get_holiday_name(self, date: Optional[date] = None) -> Optional[str]:
        """
        Obtiene el nombre del festivo de una fecha.
        
        Args:
            date: Fecha a verificar. Si no se proporciona, usa la fecha de referencia.
        
        Returns:
            Nombre del festivo o None si no es festivo.
        """
        check_date = date or self._reference_date
        
        # Verificar si es domingo
        sunday_name = HolidayService.check_sunday(check_date)
        if sunday_name:
            return sunday_name
        
        # Verificar festivos fijos
        fixed_name = HolidayService.check_fixed_holiday(check_date, self.FIXED_HOLIDAYS)
        if fixed_name:
            return fixed_name
        
        # Verificar festivos móviles
        movable_holidays = self._get_movable_holidays(check_date.year)
        movable_name = HolidayService.check_movable_holiday(check_date, movable_holidays)
        if movable_name:
            return movable_name
        
        # Verificar festivos basados en Pascua
        easter_holidays = self._get_easter_based_holidays(check_date.year)
        easter_name = HolidayService.check_movable_holiday(check_date, easter_holidays)
        if easter_name:
            return easter_name
        
        return None
    
    def get_all_holidays(self, year: int) -> Dict[Tuple[int, int], str]:
        """
        Obtiene todos los festivos de un año.
        
        Args:
            year: Año para el cual obtener los festivos.
        
        Returns:
            Diccionario con tuplas (mes, día) como clave y nombre del festivo como valor.
        """
        fixed_holidays = self.FIXED_HOLIDAYS.copy()
        movable_holidays = self._get_movable_holidays(year)
        easter_holidays = self._get_easter_based_holidays(year)
        
        return HolidayService.merge_holidays(
            fixed_holidays,
            movable_holidays,
            easter_holidays
        )
    
    def _get_movable_holidays(self, year: int) -> Dict[Tuple[int, int], str]:
        """
        Calcula los festivos móviles para un año dado aplicando la Ley Emiliani.
        
        Args:
            year: Año para el cual calcular los festivos.
        
        Returns:
            Diccionario con las fechas ajustadas y nombres de los festivos.
        """
        return HolidayService.calculate_movable_holidays(
            year,
            self.MOVABLE_HOLIDAYS_ORIGINAL,
            apply_emiliani=True
        )
    
    def _get_easter_based_holidays(self, year: int) -> Dict[Tuple[int, int], str]:
        """
        Calcula los festivos basados en Pascua para un año dado.
        
        Args:
            year: Año para el cual calcular los festivos.
        
        Returns:
            Diccionario con las fechas y nombres de los festivos basados en Pascua.
        """
        return HolidayService.calculate_easter_based_holidays(
            year,
            self.EASTER_BASED_HOLIDAYS,
            apply_emiliani=True
        )
