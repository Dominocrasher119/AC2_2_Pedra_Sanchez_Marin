# Grupo: B
# Integrantes: Roger Pedra Vilalta, Iker Sánchez Prieto y Bernat Marín López

# Práctica 3: Método de Monte Carlo y Simulación Computacional
# Asignatura: Fundamentos de la Ingeniería
# Escola Universitària d'Informàtica "Tomàs Cerdà"



# Módulo: graficas.py
# Responsable: Roger Pedra Vilalta
# Descripción: genera las gráficas de resultados con matplotlib:
#   - dispersión de puntos dentro/fuera del círculo
#   - error relativo frente a N y tiempo de ejecución frente a N

import os

from montecarlo.config import CARPETA_RESULTADOS

COLOR_DENTRO = "#2A6CB5"
COLOR_FUERA = "#C46A2E"


def graficar_resultados(resultados, radio, mostrar=False, prefijo="montecarlo"):
    """Dibuja las gráficas. Si mostrar es True las enseña en pantalla
    (por ejemplo, en el notebook); si no, las guarda como PNG."""
    try:
        import matplotlib.pyplot as plt
        from matplotlib.patches import Circle
    except ImportError:
        print("matplotlib no está instalado: se omiten las gráficas.")
        return

    figuras = {}

    # --- Gráfica de dispersión con los puntos de la primera simulación ---
    con_puntos = [r for r in resultados if r["puntos"]]
    if con_puntos:
        res = con_puntos[0]
        dentro = [(x, y) for x, y, d in res["puntos"] if d]
        fuera = [(x, y) for x, y, d in res["puntos"] if not d]
        fig, ax = plt.subplots(figsize=(5, 5))
        ax.scatter(*zip(*dentro), s=6, color=COLOR_DENTRO, label="Dentro")
        if fuera:
            ax.scatter(*zip(*fuera), s=6, color=COLOR_FUERA, label="Fuera")
        ax.add_patch(Circle((0, 0), radio, fill=False, color="#333333"))
        ax.set_aspect("equal")
        ax.set_xlabel("x (unidades de longitud)")
        ax.set_ylabel("y (unidades de longitud)")
        ax.set_title(f"N = {res['N']:,} puntos ({res['dentro']:,} dentro)")
        ax.legend(loc="upper right")
        figuras["dispersion"] = fig

    # --- Error relativo y tiempo frente a N (dos gráficas, un eje cada una) ---
    if len(resultados) > 1:
        ns = [r["N"] for r in resultados]
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
        ax1.plot(ns, [r["error_rel_area"] for r in resultados], "o-",
                 color=COLOR_DENTRO)
        ax1.set_xscale("log"); ax1.set_yscale("log")
        ax1.set_xlabel("N (puntos)"); ax1.set_ylabel("Error relativo (%)")
        ax1.set_title("Error relativo frente a N")
        ax2.plot(ns, [r["tiempo_s"] for r in resultados], "o-",
                 color=COLOR_DENTRO)
        ax2.set_xscale("log"); ax2.set_yscale("log")
        ax2.set_xlabel("N (puntos)"); ax2.set_ylabel("Tiempo (s)")
        ax2.set_title("Tiempo de ejecución frente a N")
        fig.tight_layout()
        figuras["analisis"] = fig

    if mostrar:
        plt.show()
    else:
        os.makedirs(CARPETA_RESULTADOS, exist_ok=True)
        for nombre, fig in figuras.items():
            ruta = os.path.join(CARPETA_RESULTADOS, f"{prefijo}_{nombre}.png")
            fig.savefig(ruta, dpi=150, bbox_inches="tight")
            print(f"Gráfica guardada en '{ruta}'.")
    for fig in figuras.values():
        plt.close(fig)
