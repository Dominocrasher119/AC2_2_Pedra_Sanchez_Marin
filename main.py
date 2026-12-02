# Grupo: B
# Integrantes: Roger Pedra Vilalta, Iker Sánchez Prieto y Bernat Marín López

# Práctica 3: Método de Monte Carlo y Simulación Computacional
# Asignatura: Fundamentos de la Ingeniería
# Escola Universitària d'Informàtica "Tomàs Cerdà"



# Módulo: main.py
# Responsable: Roger Pedra Vilalta
# Descripción: programa principal. Une los módulos del paquete montecarlo:
#   entrada -> simulación y cálculos -> salida -> gráficas

# Uso:
#   python main.py            (ejecución interactiva)
#   python main.py --json     (además guarda los resultados en JSON)

import sys

from montecarlo.entrada import solicitar_datos
from montecarlo.calculos import ejecutar_simulacion
from montecarlo.salida import mostrar_resultados, guardar_resultados
from montecarlo.graficas import graficar_resultados


def main():
    # 1. Datos del usuario
    radio, semilla, lista_n = solicitar_datos()

    # 2. Simulaciones (una por cada valor de N)
    resultados = []
    for i, n in enumerate(lista_n):
        # Se guardan los puntos solo de la primera simulación (la más pequeña)
        # para la gráfica de dispersión, sin gastar memoria en las grandes.
        guardar = (i == 0 and n <= 10_000)
        print(f"Simulando con N = {n:,} puntos...")
        resultados.append(ejecutar_simulacion(radio, n, semilla, guardar))

    # 3. Resultados por pantalla, gráficas y (opcional) JSON
    mostrar_resultados(resultados, radio, semilla)
    graficar_resultados(resultados, radio)
    if "--json" in sys.argv:
        guardar_resultados(resultados, radio, semilla)


if __name__ == "__main__":
    main()
