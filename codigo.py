import matplotlib.pyplot as plt

catergorias = ['A', 'B', 'C', 'D', 'E', 'F']
valores = [23, 45, 56, 78, 213, 76]

colores = ['red', 'blue', 'green', 'orange', 'purple', 'brown']

plt.bar(catergorias, valores, color=colores)

plt.xlabel('Categorías')
plt.ylabel('Valores')
plt.title('Gráfico de Barras con Colores')
plt.show()