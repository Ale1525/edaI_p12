from insertionSort import insertionSort
from quickSort import quicksort
import random
from time import time
import matplotlib.pyplot as plt

# Tamaños de listas a probar: 100, 200, ..., 2000
datos = [ii * 100 for ii in range(1, 21)]

tiempo_is = []  # tiempos de insertion sort
tiempo_qs = []  # tiempos de quick sort

for ii in datos:
    lista_is = random.sample(range(0, 10000000), ii)
    lista_qs = lista_is.copy()  # misma lista para comparación justa

    t0 = time()
    insertionSort(lista_is)
    tiempo_is.append(round(time() - t0, 6))

    t0 = time()
    quicksort(lista_qs)
    tiempo_qs.append(round(time() - t0, 6))

# Tiempos totales
print(f"Total insertion sort: {sum(tiempo_is):.6f} s")
print(f"Total quick sort:     {sum(tiempo_qs):.6f} s")

# Gráfica
fig, ax = plt.subplots()
ax.plot(datos, tiempo_is, label="insert sort", marker="*", color="r")
ax.plot(datos, tiempo_qs, label="quick sort",  marker="o", color="b")
ax.set_xlabel('Datos')
ax.set_ylabel('Tiempo [s]')
ax.grid(True)
ax.legend(loc=2)
plt.title('Tiempo de ejecución [s] (insert vs. quick)')
plt.show()