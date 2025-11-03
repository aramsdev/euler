# Problema de ejemplo: dy/dt = t*(1 - y), y(0) = 0
# Solución exacta usando separación de variables: y(t) = 1 - exp(-t^2/2)

import numpy as np
import matplotlib.pyplot as plt

# Parámetros de la simulación
h = 0.2           # Paso de tiempo
t0 = 0            # Tiempo inicial
tf = 1            # Tiempo final
y0 = 0            # Condición inicial

# Crear vector de tiempo
t = np.arange(t0, tf + h, h)

y_euler = np.zeros(len(t))
y_euler[0] = y0

for i in range(1, len(t)):
    y_euler[i] = y_euler[i-1] + h * (t[i-1] * (1 - y_euler[i-1]))

y_exacta = 1 - np.exp(-t**2 / 2)

# Graficar
plt.plot(t, y_euler, 'o-', label='Euler')
plt.plot(t, y_exacta, 's-', label='Solución exacta')
plt.xlabel('t')
plt.ylabel('y(t)')
plt.title('Ecuación diferencial separable: Euler vs Exacta')
plt.grid(True)
plt.legend()
plt.show()
