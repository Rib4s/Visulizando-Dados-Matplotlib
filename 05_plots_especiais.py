import matplotlib.pyplot as plt
import numpy as np
from random import sample

x = np.linspace(0, 5, 11)
y = x ** 2

plt.scatter(x, y)

data = sample(range(1, 1000), 100)
plt.hist(data)

data2 = [np.random.normal(0, std, 100) for std in range(1, 4)]
plt.boxplot(data2)