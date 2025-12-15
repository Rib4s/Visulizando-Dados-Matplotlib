import matplotlib.pyplot as plt
import numpy as np

### Funções Básicas ###

x = np.linspace(0, 5, 11)
y = x ** 2

# Plotagem básica
plt.plot(x, y, 'red')
plt.xlabel('Eixo X')
plt.ylabel('Eixo Y')
plt.title('Título')

# Subplotagem
plt.subplot(1, 2, 1)
plt.plot(x, y, 'r--')
plt.subplot(1, 2, 2)
plt.plot(x, y, 'g*-')