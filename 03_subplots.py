import matplotlib.pyplot as plt
import numpy as np

### Subplots ###

x = np.linspace(0, 5, 11)
y = x ** 2

# Criando um gráfico com subplot
fig, ax = plt.subplots()
ax.plot(x, y, 'r--')
ax.set_title('Título do nosso subplot')

# Criando dois gráficos
fig, ax = plt.subplots(nrows=1, ncols=2)

for axis in ax:
    axis.plot(x, y, 'r')
    axis.set_title('Título')

    plt.tight_layout()

ax[0].plot(x, y, 'red')
ax[1].plot(x, y, 'green')

# Ajustando a figsize (área do gráfico)
fig, ax = plt.subplots(nrows=1, ncols=2, figsize=(30, 8))

for axis in ax:
    axis.plot(x, y, 'r')

fig, ax = plt.subplots(nrows=2, ncols=2)