from datetime import date, timedelta
from typing import Dict, Tuple, Optional, Set

from ..utils.easter import calculate_easter_date
from ..utils.date_utils import is_sunday, apply_emiliani_law


class HolidayService:
    """
    Servicio que proporciona métodos auxiliares para el cálculo de festivos.
    
    Esta clase encapsula la lógica común para trabajar con festivos,
    permitiendo que las implementaciones de países se enfoquen en sus
    reglas específicas.
    """
    
    @staticmethod
    def check_fixed_holiday(
        check_date: date,
        fixed_holidays: Dict[Tuple[int, int], str]
    ) -> Optional[str]:
        """
        Verifica si una fecha corresponde a un festivo fijo.
        
        Args:
            check_date: Fecha a verificar.
            fixed_holidays: Diccionario con tuplas (mes, día) como clave
                          y nombre del festivo como valor.
        
        Returns:
            Nombre del festivo si es un festivo fijo, None en caso contrario.
        """
        key = (check_date.month, check_date.day)
        return fixed_holidays.get(key)
    
    @staticmethod
    def check_movable_holiday(
        check_date: date,
        movable_holidays: Dict[Tuple[int, int], str]
    ) -> Optional[str]:
        """
        Verifica si una fecha corresponde a un festivo móvil.
        
        Args:
            check_date: Fecha a verificar.
            movable_holidays: Diccionario con tuplas (mes, día) como clave
                            y nombre del festivo como valor.
        
        Returns:
            Nombre del festivo si es un festivo móvil, None en caso contrario.
        """
        key = (check_date.month, check_date.day)
        return movable_holidays.get(key)
    
    @staticmethod
    def calculate_movable_holidays(
        year: int,
        original_dates: Dict[Tuple[int, int], str],
        apply_emiliani: bool = True
    ) -> Dict[Tuple[int, int], str]:
        """
        Calcula los festivos móviles para un año dado.
        
        Args:
            year: Año para el cual calcular los festivos.
            original_dates: Diccionario con fechas originales (mes, día) y nombres.
            apply_emiliani: Si es True, aplica la Ley Emiliani (mover al lunes más cercano).
        
        Returns:
            Diccionario con las fechas ajustadas y nombres de los festivos.
        """
        holidays = {}
        
        for (month, day), name in original_dates.items():
            original_date = date(year, month, day)
            
            if apply_emiliani:
                moved_date = apply_emiliani_law(original_date)
            else:
                moved_date = original_date
            
            holidays[(moved_date.month, moved_date.day)] = name
        
        return holidays
    
    @staticmethod
    def calculate_easter_based_holidays(
        year: int,
        easter_offsets: Dict[str, int],
        apply_emiliani: bool = True
    ) -> Dict[Tuple[int, int], str]:
        """
        Calcula festivos basados en la fecha de Pascua.
        
        Args:
            year: Año para el cual calcular los festivos.
            easter_offsets: Diccionario con nombres de festivos y días de diferencia
                          desde Pascua (positivo = después, negativo = antes).
            apply_emiliani: Si es True, aplica la Ley Emiliani a los festivos
                          que no son Jueves o Viernes Santo.
        
        Returns:
            Diccionario con fechas y nombres de los festivos basados en Pascua.
        """
        easter = calculate_easter_date(year)
        holidays = {}
        
        for name, offset in easter_offsets.items():
            holiday_date = easter + timedelta(days=offset)
            
            # Aplicar Ley Emiliani solo si no es Jueves o Viernes Santo
            if apply_emiliani and name not in ("Jueves Santo", "Viernes Santo"):
                holiday_date = apply_emiliani_law(holiday_date)
            
            holidays[(holiday_date.month, holiday_date.day)] = name
        
        return holidays
    
    @staticmethod
    def check_sunday(check_date: date, consider_sunday_holiday: bool = True) -> Optional[str]:
        """
        Verifica si una fecha es domingo y debe considerarse festivo.
        
        Args:
            check_date: Fecha a verificar.
            consider_sunday_holiday: Si es True, los domingos se consideran festivos.
        
        Returns:
            "Domingo" si es domingo y se considera festivo, None en caso contrario.
        """
        if consider_sunday_holiday and is_sunday(check_date):
            return "Domingo"
        return None
    
    @staticmethod
    def merge_holidays(*holiday_dicts: Dict[Tuple[int, int], str]) -> Dict[Tuple[int, int], str]:
        """
        Combina múltiples diccionarios de festivos.
        
        Args:
            *holiday_dicts: Uno o más diccionarios de festivos a combinar.
        
        Returns:
            Diccionario combinado con todos los festivos.
        
        Nota:
            Si hay conflictos (mismo día, diferentes nombres), el último
            diccionario tiene prioridad.
        """
        result = {}
        for holiday_dict in holiday_dicts:
            result.update(holiday_dict)
        return result

