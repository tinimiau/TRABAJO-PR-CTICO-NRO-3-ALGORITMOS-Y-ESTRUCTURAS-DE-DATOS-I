
class GeneradorLCG:
    def __init__(self, semilla):
        self.semilla = semilla
        self.a = 2
        self.c = 3
        self.m = 10

    def siguiente(self):
        self.semilla = (self.a * self.semilla + self.c) % self.m
        return self.semilla / self.m


g = GeneradorLCG(5)

print("Numeros generados:")
for i in range(10):
    print(g.siguiente())



# 2) DISTRIBUCION


g = GeneradorLCG(5)  
contador = [0,0,0,0,0,0,0,0,0,0]

for i in range(50):
    num = g.siguiente()
    indice = int(num * 10)
    contador[indice] += 1

print("\nDistribucion:")
print(contador)



# 3) PERMUTACIONES Y ORDENAMIENTO


import random

lista = [1,2,3,4,5]

random.shuffle(lista)
print("\nLista mezclada:", lista)

lista.sort()
print("Lista ordenada:", lista)



# SIMULACION SIMPLE


print("\nSimulacion de eventos:")

for i in range(10):
    print(random.randint(0,3))