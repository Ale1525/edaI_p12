def quicksort(lista):
    quicksort_aux(lista, 0, len(lista) - 1)

def quicksort_aux(lista, inicio, fin):
    if inicio < fin:
        pivote = particion(lista, inicio, fin)
        quicksort_aux(lista, inicio, pivote - 1)
        quicksort_aux(lista, pivote + 1, fin)

def particion(lista, inicio, fin):
    pivote = lista[inicio]           # primer elemento como pivote
    izquierda = inicio + 1
    derecha = fin
    bandera = False
    while not bandera:
        while izquierda <= derecha and lista[izquierda] <= pivote:
            izquierda += 1
        while lista[derecha] >= pivote and derecha >= izquierda:
            derecha -= 1
        if derecha < izquierda:
            bandera = True
        else:
            lista[izquierda], lista[derecha] = lista[derecha], lista[izquierda]
    lista[inicio], lista[derecha] = lista[derecha], lista[inicio]
    return derecha