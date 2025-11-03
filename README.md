# Ecuación Diferencial Separable: Euler vs Solución Exacta

## Descripción del Problema
Este proyecto resuelve la ecuación diferencial separable:

\[
\frac{dy}{dt} = t(1 - y), \quad y(0) = 0
\]

Utilizando dos enfoques: un **método analítico** (separación de variables) para obtener la solución exacta, y el **método numérico de Euler** para aproximar la solución. El intervalo de tiempo considerado es \( t \in [0,1] \) con un paso \( h = 0.2 \).

## Solución Exacta
Mediante separación de variables, la solución exacta es:

\[
y(t) = 1 - e^{-t^2 / 2}
\]

Esta expresión permite observar directamente el comportamiento de la solución para cualquier valor de \( t \).

## Método de Euler
El método de Euler se implementa paso a paso: para cada incremento de tiempo \(h\), se actualiza la aproximación de \(y\) usando la pendiente de la función en el punto actual:

\[
y_{n+1} = y_n + h \cdot f(t_n, y_n)\]

En este caso, \( f(t, y) = t(1 - y) \).

## Uso del Código
1. Ejecutar el script `separable_euler_example.py`.
2. Se generará un gráfico comparando la **solución exacta** y la **aproximación con Euler**.

## Observaciones
- La solución exacta proporciona una visión global y continua del comportamiento del sistema.
- El método de Euler muestra cómo se aproximan los valores paso a paso, útil para entender el comportamiento numérico y explorar casos donde no existe solución analítica.

## Librerías utilizadas
- `numpy` para cálculos numéricos.
- `matplotlib` para la visualización gráfica.
