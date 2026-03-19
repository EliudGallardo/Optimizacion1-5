numeros=[1,2,3,4,5]

total=0

for i in range(len(numeros)):
    total=total+numeros[i]

print(total)

#1. ¿Qué hace el código?
#Suma todos los elementos de la lista numeros y muestra el resultado
#Resultado: 15

#2. Problemas de estilo
#Usa range(len(...)) innecesariamente 
#No es “Pythonico”
#Falta de espacios (legibilidad baja)
#Se puede simplificar mucho

#3. ¿Cómo mejorarlo?
#Forma más limpia:
#numeros = [1, 2, 3, 4, 5]
#total = sum(numeros)
#print(total)

