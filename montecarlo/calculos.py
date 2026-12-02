# Grupo: B
# Integrantes: Roger Pedra Vilalta, Iker Sánchez Prieto y Bernat Marín López

# Práctica 3: Método de Monte Carlo y Simulación Computacional
# Asignatura: Fundamentos de la Ingeniería
# Escola Universitària d'Informàtica "Tomàs Cerdà"



# Módulo: calculos.py
# Responsable: Iker Sánchez Prieto
# Descripción: a partir del conteo de puntos estima pi y el área del círculo,
# calcula los errores respecto a los valores teóricos y mide el tiempo.

import math
import time

from montecarlo.simulacion import simular_puntos


def calcular_estimaciones(dentro, total, radio):
    """A partir del conteo calcula:
       P     = puntos_dentro / puntos_totales   (≈ pi/4)
       pi    ≈ 4·P
       Área  ≈ P·(2r)²  (proporción del área del cuadrado)"""
    p = dentro / total
    pi_estimado = 4 * p
    area_estimada = p * (2 * radio) ** 2
    return p, pi_estimado, area_estimada


def calcular_errores(valor_estimado, valor_teorico):
    """Error absoluto = |estimado - teórico|
       Error relativo = error absoluto / teórico · 100 (%)"""
    error_absoluto = abs(valor_estimado - valor_teorico)
    error_relativo = error_absoluto / valor_teorico * 100
    return error_absoluto, error_relativo


def ejecutar_simulacion(radio, n, semilla, guardar_puntos=False):
    """Ejecuta una simulación completa para un N, mide el tiempo real de la
    simulación (generación + conteo) y devuelve todos los resultados."""
    inicio = time.perf_counter()
    dentro, puntos = simular_puntos(radio, n, semilla, guardar_puntos)
    tiempo = time.perf_counter() - inicio

    p, pi_est, area_est = calcular_estimaciones(dentro, n, radio)
    area_teorica = math.pi * radio ** 2          # valor teórico: pi·r²
    err_abs_pi, err_rel_pi = calcular_errores(pi_est, math.pi)
    err_abs_area, err_rel_area = calcular_errores(area_est, area_teorica)

    return {
        "N": n,
        "dentro": dentro,
        "P": p,
        "pi_estimado": pi_est,
        "area_estimada": area_est,
        "area_teorica": area_teorica,
        "error_abs_pi": err_abs_pi,
        "error_rel_pi": err_rel_pi,
        "error_abs_area": err_abs_area,
        "error_rel_area": err_rel_area,
        "tiempo_s": tiempo,
        "puntos": puntos,
    }
