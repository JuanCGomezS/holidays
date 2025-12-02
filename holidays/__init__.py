from .core.holidays import Holidays
from .core.registry import CountryRegistry

# Funciones de conveniencia para mantener compatibilidad con la API anterior
def get_country(country: str = "CO", date=None):
    """
    Obtiene una instancia de Holidays para un país específico.
    
    Args:
        country: Código del país (ISO 3166-1 alpha-2). Por defecto "CO" (Colombia).
        date: Fecha de referencia (opcional).
    
    Returns:
        Instancia de Holidays para el país especificado.
    """
    return Holidays(country, date)


def register_country(country_code: str, country_class):
    """
    Registra un país en el sistema.
    
    Args:
        country_code: Código del país (ISO 3166-1 alpha-2).
        country_class: Clase que implementa CountryHolidays.
    """
    CountryRegistry.register(country_code, country_class)


def get_available_countries():
    """
    Obtiene la lista de países disponibles.
    
    Returns:
        Diccionario con código de país como clave y nombre como valor.
    """
    return CountryRegistry.get_all()


__version__ = "0.1.0"
__all__ = [
    "Holidays",
    "get_country",
    "register_country",
    "get_available_countries",
    "CountryRegistry",
]

# Registrar países disponibles
from . import countries  # noqa: E402, F401
