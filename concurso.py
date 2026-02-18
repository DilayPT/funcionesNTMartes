#crear una lista de 200 notas
# se deben realizar librerias para facilitar el trabajo

import random
numeroAleatorio = random.randint(1,5)
print(f"El numero aleatorio es: {numeroAleatorio}")
notas = []
for i in range(5):
    nota = random.randint(1,5)
    #como agrego un elemento a la lista
    notas.append(nota)

#probando los metodos de las listas, se conocen como listmethods
#notas.insert(0,45)
#notas.remove(2)
#notas.pop(0)
#notas.sort(reverse=True)
#valor=notas.index(45)
notas.clear()
print(notas)