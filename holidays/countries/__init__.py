from .colombia import ColombiaHolidays
from ..core.registry import CountryRegistry

CountryRegistry.register("CO", ColombiaHolidays)

__all__ = ["ColombiaHolidays"]
