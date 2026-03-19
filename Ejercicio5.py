numeros = [5, 10, 15, 20, 25]

def calcular_promedio(lista):
    return sum(lista) / len(lista)


def encontrar_maximo(lista):
    return max(lista)


def encontrar_minimo(lista):
    return min(lista)



print("Promedio:", calcular_promedio(numeros))
print("Máximo:", encontrar_maximo(numeros))
print("Mínimo:", encontrar_minimo(numeros))