# Grupo: B
# Integrantes: Roger Pedra Vilalta, Iker Sánchez Prieto y Bernat Marín López

# Práctica 3: Método de Monte Carlo y Simulación Computacional
# Asignatura: Fundamentos de la Ingeniería
# Escola Universitària d'Informàtica "Tomàs Cerdà"



# Módulo: entrada.py
# Responsable: Bernat Marín López
# Descripción: solicita y valida los datos que introduce el usuario.


from montecarlo.config import RADIO_POR_DEFECTO, SEMILLA_POR_DEFECTO, VALORES_N


def leer_numero(mensaje, tipo, por_defecto, minimo):
    """Pide un número por teclado y repite la pregunta hasta que sea válido.
    Si el usuario no escribe nada, devuelve el valor por defecto."""
    while True:
        texto = input(f"{mensaje} [{por_defecto}]: ").strip()
        if texto == "":
            return por_defecto
        try:
            valor = tipo(texto.replace(",", "."))   # acepta coma decimal para hacer mas amigable la UX
        except ValueError:
            print("  Valor no válido, inténtalo de nuevo.")
            continue
        if valor < minimo:
            print(f"  El valor debe ser mayor o igual que {minimo}.")
            continue
        return valor


def solicitar_datos():
    """Solicita al usuario el radio, la semilla y el modo de ejecución.

    Modo 1: una única simulación con el número de puntos que elija el usuario.
    Modo 2: experimento completo con 1 000, 10 000, 100 000 y 1 000 000 puntos.
    Devuelve (radio, semilla, lista_de_N)."""
    print("=== Método de Monte Carlo: estimación del área del círculo y de pi ===")
    radio = leer_numero("Radio del círculo r", float, RADIO_POR_DEFECTO, 1e-9)
    semilla = leer_numero("Semilla aleatoria (para reproducir resultados)",
                          int, SEMILLA_POR_DEFECTO, 0)
    modo = leer_numero("Modo: 1 = un valor de N, 2 = experimento completo",
                       int, 2, 1)
    if modo == 1:
        n = leer_numero("Número de puntos N", int, 10_000, 1)
        return radio, semilla, [n]
    return radio, semilla, list(VALORES_N)
