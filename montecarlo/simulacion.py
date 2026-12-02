# Grupo: B
# Integrantes: Roger Pedra Vilalta, Iker Sánchez Prieto y Bernat Marín López

# Práctica 3: Método de Monte Carlo y Simulación Computacional
# Asignatura: Fundamentos de la Ingeniería
# Escola Universitària d'Informàtica "Tomàs Cerdà"



# Módulo: simulacion.py
# Responsable: Bernat Marín López
# Descripción: núcleo del método de Monte Carlo. Genera puntos aleatorios en
# el cuadrado de lado 2r y cuenta los que caen dentro del círculo de radio r.
# =============================================================================

import random


def simular_puntos(radio, n, semilla, guardar_puntos=False):
    """Genera n puntos (x, y) uniformes en el cuadrado [-r, r] x [-r, r]
    y cuenta cuántos cumplen x² + y² <= r² (es decir, están dentro del círculo).

    Si guardar_puntos es True, devuelve también la lista de puntos con su
    clasificación (útil para dibujar la gráfica de dispersión)."""
    generador = random.Random(semilla)   # semilla fija -> resultados reproducibles para poder ejecutar repetidamente y recibir los mismos resultados
    r2 = radio * radio
    dentro = 0
    puntos = [] if guardar_puntos else None

    for _ in range(n):
        x = generador.uniform(-radio, radio)
        y = generador.uniform(-radio, radio)
        es_dentro = x * x + y * y <= r2      # condición de pertenencia al círculo
        if es_dentro:
            dentro += 1
        if guardar_puntos:
            puntos.append((x, y, es_dentro))

    return dentro, puntos
