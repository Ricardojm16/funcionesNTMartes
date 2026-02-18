#Creamos una lista de 200 notas

#En python debo usar librerías para facilitar mi trbajo

import random
numeroAleatorio=random.randint(1,5)
print(f"el numero generado fue:{numeroAleatorio}")

notas=[]
for i in range (5):
    nota=random.randint(0,45)
    #como agrego un elemento a una lista
    notas.append(nota)

#probando los metodos de las listas(list methods)
#notas.insert(0,45)
#notas.remove(1)
#notas.pop(0)
#print(notas)
#notas.sort(reverse=True)
#valor=notas.index(0)
#print(notas)

notas.clear()
print(notas)
