# Grupo: B
# Integrantes: Roger Pedra Vilalta, Iker Sánchez Prieto y Bernat Marín López

# Práctica 3: Método de Monte Carlo y Simulación Computacional
# Asignatura: Fundamentos de la Ingeniería
# Escola Universitària d'Informàtica "Tomàs Cerdà"



# Módulo: salida.py
# Responsable: Iker Sánchez Prieto
# Descripción: muestra los resultados por pantalla en forma de tabla y los
# guarda en un archivo JSON para poder usarlos en el informe.

import json
import math
import os

from montecarlo.config import CARPETA_RESULTADOS


def mostrar_resultados(resultados, radio, semilla):
    """Muestra por pantalla una tabla con las estimaciones y los errores."""
    area_teorica = math.pi * radio ** 2
    print()
    print(f"Radio r = {radio}   Semilla = {semilla}")
    print(f"Valor teórico de pi       = {math.pi:.6f}")
    print(f"Área teórica (pi·r²)      = {area_teorica:.6f}")
    print("-" * 96)
    print(f"{'N':>10} | {'Dentro':>8} | {'pi estimado':>11} | {'Área est.':>10} | "
          f"{'Err. abs.':>10} | {'Err. rel. (%)':>13} | {'Tiempo (s)':>10}")
    print("-" * 96)
    for r in resultados:
        print(f"{r['N']:>10,} | {r['dentro']:>8,} | {r['pi_estimado']:>11.6f} | "
              f"{r['area_estimada']:>10.6f} | {r['error_abs_area']:>10.6f} | "
              f"{r['error_rel_area']:>13.4f} | {r['tiempo_s']:>10.4f}")
    print("-" * 96)
    print("Errores calculados sobre el área; el error relativo de pi es el mismo.")


def guardar_resultados(resultados, radio, semilla,
                       nombre="resultados_montecarlo.json"):
    """Guarda los resultados en JSON dentro de la carpeta de resultados."""
    os.makedirs(CARPETA_RESULTADOS, exist_ok=True)
    ruta = os.path.join(CARPETA_RESULTADOS, nombre)
    datos = {"radio": radio, "semilla": semilla, "resultados": resultados}
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=1)
    print(f"Resultados guardados en '{ruta}'.")
