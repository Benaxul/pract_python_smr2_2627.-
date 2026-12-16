import random 

class Mascota:

    def __init__(self, nombre):
    self.energia = 50
    self.nombre = nombre
    self.hambre = 50


    def comer(self):
        comida = random.randint(10, 25)
        self.hambre = self.hambre - comida

    if  self.hambre < 0:
        self.hambre = 0

        print (self.hambre)

def jugar(self):
     self.energía - 20
     self.hambre + 15

    if self.energía >=20:
    print(está muy cansada para jugar)


def estado(self):
    print("nombre de l a mcascota:", self.nombre)
    print(("energía"), self.energía)        
    print(("hambre"), self.hambre)

input("Introduce el nombre de la mascota: ")

mi_mascota = Mascota(nombre)

while true:

    print("\n--- MENÚ ---") #buscado como hacer un menu en python
    print("1. Comer")
    print("2. Jugar")
    print("3. Ver estado")
    print("4. Ladrar")
    print("5. Maullar")
    print("6. Dormir")
    print("7. Salir")
    
