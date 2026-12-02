# Grupo: B
# Integrantes: Roger Pedra Vilalta, Iker Sánchez Prieto y Bernat Marín López

# Práctica 3: Método de Monte Carlo y Simulación Computacional
# Asignatura: Fundamentos de la Ingeniería
# Escola Universitària d'Informàtica "Tomàs Cerdà"



# Módulo: config.py
# Responsable: Bernat Marín López
# Descripción: valores de configuración compartidos por todo el programa.
# Se centralizan aquí para no repetir números en otros módulos.


# Valores por defecto (se usan si el usuario pulsa Intro sin escribir nada)
RADIO_POR_DEFECTO = 1.0
SEMILLA_POR_DEFECTO = 42

# Número de puntos que pide analizar el enunciado
VALORES_N = [1_000, 10_000, 100_000, 1_000_000]

# Carpeta donde se guardan las gráficas y los resultados en JSON
CARPETA_RESULTADOS = "resultados"
