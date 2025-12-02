from datetime import date, timedelta


def is_sunday(check_date: date) -> bool:
    """
    Verifica si una fecha es domingo.
    
    Args:
        check_date: Fecha a verificar.
    
    Returns:
        True si la fecha es domingo, False en caso contrario.
    
    Ejemplo:
        >>> from datetime import date
        >>> is_sunday(date(2025, 1, 5))  # 5 de enero de 2025 es domingo
        True
    """
    return check_date.weekday() == 6


def move_to_monday(target_date: date, direction: str = "next") -> date:
    """
    Mueve una fecha al lunes más cercano.
    
    Args:
        target_date: Fecha a mover.
        direction: Dirección para mover la fecha:
            - "next": Mueve al lunes siguiente si no es lunes
            - "previous": Mueve al lunes anterior si no es lunes
            - "nearest": Mueve al lunes más cercano (anterior o siguiente)
    
    Returns:
        Fecha movida al lunes correspondiente. Si ya es lunes, retorna la misma fecha.
    
    Ejemplo:
        >>> from datetime import date
        >>> move_to_monday(date(2025, 1, 5))  # 5 de enero es domingo
        datetime.date(2025, 1, 6)  # Lunes siguiente
    """
    weekday = target_date.weekday()
    
    # Si ya es lunes, retornar la misma fecha
    if weekday == 0:
        return target_date
    
    if direction == "next":
        # Mover al lunes siguiente
        days_to_add = (7 - weekday) % 7
        if days_to_add == 0:
            days_to_add = 7
        return target_date + timedelta(days=days_to_add)
    
    elif direction == "previous":
        # Mover al lunes anterior
        return target_date - timedelta(days=weekday)
    
    elif direction == "nearest":
        # Mover al lunes más cercano
        if weekday <= 3:  # Lunes a Jueves: mover al lunes anterior
            return target_date - timedelta(days=weekday)
        else:  # Viernes a Domingo: mover al lunes siguiente
            days_to_add = (7 - weekday) % 7
            if days_to_add == 0:
                days_to_add = 7
            return target_date + timedelta(days=days_to_add)
    
    else:
        raise ValueError(
            f"Dirección inválida: '{direction}'. "
            "Debe ser 'next', 'previous' o 'nearest'."
        )


def apply_emiliani_law(original_date: date) -> date:
    """
    Aplica la Ley Emiliani a una fecha.
    
    La Ley Emiliani (Ley 51 de 1983 de Colombia) establece que los festivos
    que no caen en lunes se mueven al lunes más cercano:
    - Si cae en domingo, se mueve al lunes siguiente
    - Si cae en lunes, se mantiene
    - Si cae en otro día, se mueve al lunes anterior
    
    Args:
        original_date: Fecha original a la cual aplicar la ley.
    
    Returns:
        Fecha ajustada según la Ley Emiliani.
    
    Ejemplo:
        >>> from datetime import date
        >>> apply_emiliani_law(date(2025, 1, 6))  # 6 de enero es lunes
        datetime.date(2025, 1, 6)  # Se mantiene
        >>> apply_emiliani_law(date(2025, 1, 5))  # 5 de enero es domingo
        datetime.date(2025, 1, 6)  # Se mueve al lunes siguiente
    """
    weekday = original_date.weekday()
    
    if weekday == 6:  # Domingo: mover al lunes siguiente
        return original_date + timedelta(days=1)
    elif weekday == 0:  # Lunes: mantener
        return original_date
    else:  # Martes a Sábado: mover al lunes anterior
        return original_date - timedelta(days=weekday)

