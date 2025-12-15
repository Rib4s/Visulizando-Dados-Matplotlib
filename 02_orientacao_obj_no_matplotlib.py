import matplotlib.pyplot as plt
import numpy as np

### Orientação a objetos no Matplotlib ###

x = np.linspace(0, 5, 11)
y = x ** 2

# Criando uma figura (invisível)
fig = plt.figure()
# Criando um gráfico dentro de outro na figura
axes = fig.add_axes([0.1, 0.1, 0.8, 0.8]) # esquerda, inferior, largura, altura
axes2 = fig.add_axes([0.2, 0.5, 0.4, 0.3]) # esquerda, inferior, largura, altura
axes.plot(x, y, 'blue')
axes.set_xlabel('Label x')
axes.set_ylabel('Label y')
axes.set_title('Título')
axes2.plot(y, x, 'red')
axes2.set_xlabel('Label x2')
axes2.set_ylabel('Label y2')
axes2.set_title('Título2')