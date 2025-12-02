from datetime import date


def calculate_easter_date(year: int) -> date:
    """
    Calcula la fecha de Pascua (Domingo de Resurrección) para un año dado.
    
    Utiliza el algoritmo de Meeus/Jones/Butcher, que es válido para todos
    los años del calendario gregoriano (desde 1583 en adelante).
    
    Args:
        year: Año para el cual calcular la fecha de Pascua.
    
    Returns:
        Fecha de Pascua para el año especificado.
    
    Raises:
        ValueError: Si el año es menor a 1583 (inicio del calendario gregoriano).
    
    Ejemplo:
        >>> easter = calculate_easter_date(2025)
        >>> print(easter)
        2025-04-20
    """
    if year < 1583:
        raise ValueError(
            f"El algoritmo solo es válido para años >= 1583. "
            f"Año proporcionado: {year}"
        )
    
    # Algoritmo de Meeus/Jones/Butcher
    a = year % 19
    b = year // 100
    c = year % 100
    d = b // 4
    e = b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i = c // 4
    k = c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = ((h + l - 7 * m + 114) % 31) + 1
    
    return date(year, month, day)

