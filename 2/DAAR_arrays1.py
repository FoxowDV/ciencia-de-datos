import numpy as np

array = np.array([
    [0,1,2,3],
    [4,5,6,7],
    [8,9,10,11],
])

print("Array:")
print(array)

#

print("\n----- Slicing -----")
print("\n1: Mostrar como extraer el elemento \"5\"")
print(array[1,1])
print("\n2: Extraer la segunda fila")
print(array[1,:])
print("\n3: Extraer la tercera columna")
print(array[:,3])
print("\n4: Extraer la submatriz de las 2 columnas centrales")
print(array[:,1:3])


#
import numpy.ma as ma
print("\n----- Inexación -----")
print("\n1: Muestre todos los datos mayores que \"3\"")
print(ma.masked_less(array, [3]).compressed())
print("\n2: Muestre todos los datos pares")
print(ma.masked_where(array % 2 != 0, array).compressed())



