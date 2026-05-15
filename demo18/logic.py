"""
Lógica de Cálculos Laborales — Ecuador (Código de Trabajo)
Cálculos para Liquidaciones y Beneficios Sociales.
"""

def calcular_decimo_tercero(sueldos: list[float]) -> float:
    """Suma de remuneraciones / 12."""
    if not sueldos: return 0.0
    return sum(sueldos) / 12

def calcular_decimo_cuarto(meses_trabajados: int, sbu: float = 460.0) -> float:
    """SBU proporcional a meses (para Costa/Sierra segun periodo)."""
    return (sbu / 12) * meses_trabajados

def calcular_vacaciones(total_ganado_periodo: float) -> float:
    """La 24ava parte de lo percibido en el año."""
    return total_ganado_periodo / 24

def calcular_desahucio(ultimo_sueldo: float, años_servicio: int) -> float:
    """25% del ultimo sueldo por cada año completo."""
    return (ultimo_sueldo * 0.25) * años_servicio

def calcular_despido_intempestivo(ultimo_sueldo: float, años_servicio: int) -> float:
    """
    Hasta 3 años: 3 meses de sueldo.
    Más de 3 años: 1 mes por cada año (max 25).
    """
    if años_servicio <= 3:
        return ultimo_sueldo * 3
    else:
        return ultimo_sueldo * min(años_servicio, 25)

def liquidacion_total(data: dict) -> dict:
    # Lógica simplificada para demo
    d3 = calcular_decimo_tercero(data['historial_sueldos'])
    d4 = calcular_decimo_cuarto(data['meses_acumulados_d4'])
    vac = calcular_vacaciones(sum(data['historial_sueldos']))
    
    subtotal = d3 + d4 + vac
    indemnizacion = 0.0
    
    if data['motivo'] == "Despido Intempestivo":
        indemnizacion += calcular_despido_intempestivo(data['ultimo_sueldo'], data['años_servicio'])
        indemnizacion += calcular_desahucio(data['ultimo_sueldo'], data['años_servicio'])
    elif data['motivo'] == "Renuncia / Desahucio":
        indemnizacion += calcular_desahucio(data['ultimo_sueldo'], data['años_servicio'])
        
    return {
        "decimo_tercero": round(d3, 2),
        "decimo_cuarto": round(d4, 2),
        "vacaciones": round(vac, 2),
        "indemnizaciones": round(indemnizacion, 2),
        "total": round(subtotal + indemnizacion, 2)
    }
