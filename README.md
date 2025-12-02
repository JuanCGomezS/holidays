# Holidays

Una librería Python para verificar días festivos en múltiples países. Soporta diferentes países con sus respectivas reglas y festivos, incluyendo festivos fijos, móviles y basados en cálculos religiosos.

## Características

- ✅ Soporte para múltiples países
- ✅ Verifica si hoy es festivo
- ✅ Verifica si cualquier fecha es festivo
- ✅ Lista todos los festivos de un año
- ✅ Arquitectura extensible para agregar nuevos países
- ✅ Soporte para festivos fijos, móviles y basados en cálculos (ej: Pascua)

## Países Disponibles

- 🇨🇴 **Colombia (CO)**: Incluye soporte para la Ley Emiliani (Ley 51 de 1983) y reconocimiento automático de domingos como días festivos.

## Instalación

```bash
pip install holidays
```

## Uso Rápido

### Verificar si hoy es festivo

```python
from holidays import get_country

# Usar Colombia por defecto
colombia = get_country("CO")
if colombia.is_holiday():
    print(f"Hoy es festivo: {colombia.get_holiday_name()}")
else:
    print("Hoy no es festivo")
```

### Verificar una fecha específica

```python
from datetime import datetime
from holidays import get_country

colombia = get_country("CO")
fecha = datetime(2025, 12, 25)
if colombia.is_holiday(fecha):
    print(f"Es festivo: {colombia.get_holiday_name(fecha)}")
```

### Listar todos los festivos del año

```python
from holidays import get_country

colombia = get_country("CO")
festivos_2025 = colombia.get_all_holidays(2025)
for (mes, dia), nombre in sorted(festivos_2025.items()):
    print(f"{mes:02d}/{dia:02d}: {nombre}")
```

### Ver países disponibles

```python
from holidays import get_available_countries

paises = get_available_countries()
for codigo, nombre in paises.items():
    print(f"{codigo}: {nombre}")
```

## Uso Avanzado

### Usar la clase Holidays directamente

```python
from datetime import datetime
from holidays import Holidays

checker = Holidays("CO")  # Colombia

# Verificar múltiples fechas
fechas = [
    datetime(2025, 1, 1),
    datetime(2025, 7, 20),
    datetime(2025, 12, 25),
]

for fecha in fechas:
    if checker.is_holiday(fecha):
        print(f"{fecha}: {checker.get_holiday_name(fecha)}")
```

### Agregar un nuevo país

```python
from datetime import date
from typing import Optional, Dict, Tuple
from holidays import CountryHolidays, register_country

class MiPaisHolidays(CountryHolidays):
    @property
    def country_code(self) -> str:
        return "XX"
    
    @property
    def country_name(self) -> str:
        return "Mi País"
    
    def is_holiday(self, date: Optional[date] = None) -> bool:
        # Implementar lógica de verificación
        pass
    
    def get_holiday_name(self, date: Optional[date] = None) -> Optional[str]:
        # Implementar obtención de nombre
        pass
    
    def get_all_holidays(self, year: int) -> Dict[Tuple[int, int], str]:
        # Implementar lista de festivos
        pass

# Registrar el país
register_country("XX", MiPaisHolidays)
```

## Colombia - Festivos Incluidos

### Festivos Fijos
- Año Nuevo (1 de enero)
- Día del Trabajo (1 de mayo)
- Día de la Independencia (20 de julio)
- Batalla de Boyacá (7 de agosto)
- Inmaculada Concepción (8 de diciembre)
- Navidad (25 de diciembre)

### Festivos Móviles (Ley Emiliani)
- Epifanía
- San José
- San Pedro y San Pablo
- Asunción de la Virgen
- Día de la Raza
- Todos los Santos
- Independencia de Cartagena

### Festivos basados en Pascua
- Jueves Santo
- Viernes Santo
- Ascensión del Señor
- Corpus Christi
- Sagrado Corazón

**Nota**: Todos los domingos son reconocidos como días festivos en Colombia.

## API Reference

### Funciones principales

- `get_country(country="CO", date=None)`: Obtiene una instancia de Holidays para un país específico
- `get_available_countries()`: Obtiene la lista de países disponibles
- `register_country(country_code, country_class)`: Registra un nuevo país en el sistema

### Clase Holidays

```python
checker = Holidays(country="CO", date=None)
checker.is_holiday(date=None)
checker.get_holiday_name(date=None)
checker.get_all_holidays(year)
```

### Clase base CountryHolidays

Para implementar un nuevo país, hereda de `CountryHolidays` e implementa los métodos abstractos.

## Licencia

MIT License

## Contribuciones

Las contribuciones son bienvenidas. Por favor abre un issue o pull request en GitHub.

Si deseas agregar soporte para un nuevo país, puedes:
1. Crear una nueva clase que herede de `CountryHolidays`
2. Implementar los métodos requeridos
3. Registrar el país usando `register_country()`
4. Enviar un pull request con tu implementación
