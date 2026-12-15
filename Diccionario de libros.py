import random

# Diccionario de ejemplo (cámbialo por el que os dé el profesor)
libros_paginas = {
    "Don Quijote": 863,
    "1984": 328,
    "El Hobbit": 310,
    "Drácula": 418,
    "It": 1138,
    "Harry Potter": 766,
    "La Odisea": 541,
    "El Principito": 96,
    "Crimen y Castigo": 671,
    "Los Juegos del Hambre": 374,
    "Dune": 688,
    "El Código Da Vinci": 592
}

# 1. Generar un objetivo aleatorio entre 8000 y 12000
objetivo = random.randint(8000, 12000)

print("Objetivo anual:", objetivo, "páginas")

# Ordenar los libros de menor a mayor número de páginas
libros_asc = sorted(libros_paginas.items(), key=lambda x: x[1])

# Ordenar los libros de mayor a menor número de páginas
libros_desc = sorted(libros_paginas.items(), key=lambda x: x[1], reverse=True)

# -----------------------
# Modalidad Maratón
# -----------------------

maraton = []
paginas_maraton = 0

for titulo, paginas in libros_asc:
    if paginas_maraton + paginas <= objetivo:
        maraton.append((titulo, paginas))
        paginas_maraton += paginas

# -----------------------
# Modalidad Tochos
# -----------------------

tochos = []
paginas_tochos = 0

for titulo, paginas in libros_desc:
    if paginas_tochos + paginas <= objetivo:
        tochos.append((titulo, paginas))
        paginas_tochos += paginas

# -----------------------
# Mostrar resultados
# -----------------------

print("\n--- MODALIDAD MARATÓN ---")
for libro in maraton:
    print(libro)

print("Cantidad de libros:", len(maraton))
print("Total de páginas:", paginas_maraton)

print("\n--- MODALIDAD TOCHOS ---")
for libro in tochos:
    print(libro)

print("Cantidad de libros:", len(tochos))
print("Total de páginas:", paginas_tochos)
