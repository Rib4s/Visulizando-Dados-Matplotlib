import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 5, 11)
y = x ** 2

### Custumização ###
# Rótulos de título e eixos
fig = plt.figure() # cria uma figura (área do gráfico)

ax = fig.add_axes([0, 0, 1, 1]) # define o posicionamento (dimensões)

ax.plot(x, x**2) # 1ª série de valores do gráfico
ax.plot(x, x**3) # 2ª série de valores do gráfico

ax.set_title('Título') # inserir rótulo do título
ax.set_xlabel('Eixo X') # inserir rótulo do eixo X
ax.set_ylabel('Eixo Y') # inserir rótulo do eixo Y

ax.plot(x, x**2, 'r--') # customiza a cor e tipo de linha
ax.plot(x, x**3, 'g*-') # customiza a cor e tipo de linha

# Adicionar legenda no gráfico
ax.plot(x, x**2, 'r--', label='x**2') 
ax.plot(x, x**3, 'g*-', label='x**3')
ax.legend(loc=6)

# Cores personalizadas (RGB)
ax.plot(x, x**2, label='x**2', color='#FF50AB') 
ax.plot(x, x**3, label='x**3', color="#03CDFF")

# Adicionando transparência
ax.plot(x, x**2, label='x**2', color='#FF50AB', alpha=0.5)
ax.plot(x, x**1.8, label='x**2', color='#FF50AB', alpha=1)
ax.plot(x, x**3, label='x**3', color="#03CDFF")


### Outras customizações ###
fig2, ax2 = plt.subplots(figsize=(12, 6))

# Espessura de linha
ax2.plot(x, x+1, color='red', linewidth=0.25)
ax2.plot(x, x+2, color='red', linewidth=0.50)
ax2.plot(x, x+3, color='red', linewidth=1.00)
ax2.plot(x, x+4, color='red', linewidth=2.00)

# Estilos de linhas
ax2.plot(x, x+5, color='green', lw=3, linestyle='-')
ax2.plot(x, x+6, color='green', lw=3, linestyle='-.')
ax2.plot(x, x+7, color='green', lw=3, linestyle=':')

# Traços estilizados
line, = ax2.plot(x, x+8, color='black', lw=1.50)
line.set_dashes([5, 10, 15, 10]) # definindo tamanho e espaçamento da linha

# Estilos de marcadores
ax2.plot(x, x+9, color='blue', lw=3, ls='-', marker='+')
ax2.plot(x, x+10, color='blue', lw=3, ls='--', marker='o')
ax2.plot(x, x+11, color='blue', lw=3, ls='-', marker='s')
ax2.plot(x, x+12, color='blue', lw=3, ls='-', marker='1')

# Tamanho e cor do marcador
ax2.plot(x, x+13, color='purple', lw=1, ls='-', marker='o', markersize=2)
ax2.plot(x, x+14, color='purple', lw=1, ls='-', marker='o', markersize=4)
ax2.plot(x, x+15, color='purple', lw=1, ls='-', marker='o', markersize=8, markerfacecolor='red')
ax2.plot(x, x+16, color='purple', lw=1, ls='-', marker='s', markersize=8, markerfacecolor='yellow', markeredgewidth=3, markeredgecolor='green')


fig3, axes = plt.subplots(1, 3, figsize=(12, 4))

axes[0].plot(x, x**2)
axes[0].plot(x, x**3)
axes[0].set_title('Intervalo de eixos padrão')

axes[1].plot(x, x**2)
axes[1].plot(x, x**3)
axes[1].axis('tight')
axes[1].set_title('Eixos apertados')

axes[2].plot(x, x**2)
axes[2].plot(x, x**3)
axes[2].set_ylim([0,60])
axes[2].set_xlim([2, 5])
axes[2].set_title('Intervalo de eixos com zoom')