# AC2_2_Pedra_Sanchez_Marin
# Práctica 3: Método de Monte Carlo

Estimación del **área del círculo** y del **número π** con el método de Monte Carlo, en Python.

**Asignatura:** Fundamentos de la Ingeniería

**Grupo B:** Roger Pedra Vilalta, Iker Sánchez Prieto y Bernat Marín López

---

## Idea del método

Se inscribe un círculo de radio `r` en un cuadrado de lado `2r` y se lanzan `N` puntos aleatorios uniformes dentro del cuadrado.
La probabilidad de que un punto caiga dentro del círculo es el cociente de áreas:

```
P(dentro) = πr² / (2r)² = π / 4
```

Contando los puntos que cumplen `x² + y² ≤ r²` se obtiene `P = puntos_dentro / puntos_totales`, y con ella:

```
π     ≈ 4 · P
Área  ≈ P · (2r)²
```

Errores respecto al valor teórico `πr²`:

```
Error absoluto = |estimado − teórico|
Error relativo = error absoluto / teórico · 100 %
```

## Estructura del proyecto

```
.
├── main.py                 # Programa principal: une todos los módulos
├── montecarlo/             # Paquete con el código, un módulo por responsabilidad
│   ├── __init__.py
│   ├── config.py           # Valores por defecto (radio, semilla, valores de N)
│   ├── entrada.py          # solicitar_datos(): pide y valida los datos
│   ├── simulacion.py       # simular_puntos(): genera y cuenta los puntos
│   ├── calculos.py         # Estimación de P, π y área; errores y tiempo
│   ├── salida.py           # mostrar_resultados() y guardar_resultados()
│   └── graficas.py         # Gráfica de dispersión y gráficas de error y tiempo
├── notebook/
│   └── AC2_2_Pedra_Sanchez_Marin.ipynb   # Todo el código en un solo notebook
├── resultados/             # Gráficas y JSON generados por el programa
├── requirements.txt
└── README.md
```

| Módulo | Responsable |
|---|---|
| `config.py`, `entrada.py`, `simulacion.py` | Bernat Marín López |
| `calculos.py`, `salida.py` | Iker Sánchez Prieto |
| `graficas.py`, `main.py`, notebook | Roger Pedra Vilalta |

## Cómo ejecutarlo

Requisitos: Python 3.8 o superior y `matplotlib` (solo para las gráficas).

```bash
git clone https://github.com/Dominocrasher119/AC2_2_Pedra_Sanchez_Marin
cd AC2_2_Pedra_Sanchez_Marin
pip install -r requirements.txt
python main.py
```

El programa pregunta el radio, la semilla y el modo. Si pulsas **Intro** en cada pregunta usa los valores por defecto:
`r = 1`, semilla `42` y el experimento completo con 1 000, 10 000, 100 000 y 1 000 000 puntos.

- **Modo 1:** una sola simulación con el número de puntos que elijas.
- **Modo 2:** experimento completo con los cuatro valores de N del enunciado.

Para guardar además los resultados en `resultados/resultados_montecarlo.json`:

```bash
python main.py --json
```

**Notebook:** abre `notebook/AC2_2_Pedra_Sanchez_Marin.ipynb` en Jupyter o en Google Colab y ejecuta todas las celdas. No necesita los demás archivos.

## Resultados (r = 1, semilla 42)

Valor teórico: `πr² = 3.14159`

| N | Dentro | π estimado | Área estimada | Error absoluto | Error relativo | Tiempo (s) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 000 | 795 | 3.18000 | 3.18000 | 0.03841 | 1.223 % | 0.0006 |
| 10 000 | 7 848 | 3.13920 | 3.13920 | 0.00239 | 0.076 % | 0.0022 |
| 100 000 | 78 507 | 3.14028 | 3.14028 | 0.00131 | 0.042 % | 0.0192 |
| 1 000 000 | 785 061 | 3.14024 | 3.14024 | 0.00135 | 0.043 % | 0.2233 |

Las estimaciones son reproducibles con la misma semilla; los tiempos dependen del ordenador.

![Puntos dentro y fuera del círculo](resultados/montecarlo_dispersion.png)

![Error relativo y tiempo frente a N](resultados/montecarlo_analisis.png)

## Conclusiones

- Con 1 000 000 de puntos se obtiene π ≈ 3.14024, con un error relativo del 0.043 %.
- Al aumentar N la estimación mejora en general, aunque no siempre de forma monótona: de 100 000 a 1 000 000 puntos el error sube ligeramente (0.042 % → 0.043 %) porque cada simulación es aleatoria.
- El error disminuye aproximadamente como 1/√N, mientras que el tiempo crece de forma proporcional a N: ganar precisión cuesta mucho cálculo.
- Fijar la semilla permite reproducir exactamente los resultados.
