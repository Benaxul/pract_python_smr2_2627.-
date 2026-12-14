# Recorremos todos los números del 1 al 201
for c in range(1, 202):

    # Si el número es divisible entre 15 (3 y 5 a la vez)
    # mostramos "pinpon"
    if c % 15 == 0:
        print("pinpon")

    # Si no, comprobamos si es divisible entre 3
    elif c % 3 == 0:
        print("pin")

    # Si no, comprobamos si es divisible entre 5
    elif c % 5 == 0:
        print("pon")

    # Si no cumple ninguna de las condiciones anteriores,
    # mostramos el propio número
    else:
        print(c)
