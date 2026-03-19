for i in lista:
    for j in lista:
        print(i, j)
        
#1.Complejidad:
# O(n²) (cuadrática)

#2. ¿Por qué es problemático?
#Crece muy rápido
#Si la lista es grande -> el programa se vuelve lento
#Ejemplo:
#10 elementos -> 100 operaciones
#1000 elementos -> 1,000,000 operaciones 

#3. ¿Cómo evitarlo
#Evitar ciclos anidados si no son necesarios
#Usar estructuras como:
#diccionarios, sets, Reducir comparaciones innecesarias
#Ejemplo:
#usar set para búsquedas rápidas
#conjunto = set(lista)