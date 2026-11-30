# Grupo: B
# Integrantes: Roger Pedra, Iker Sánchez y Bernat Marín

# Práctica 3: Método de Monte Carlo
# Asignatura: Fundamentos de la Ingeniería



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
