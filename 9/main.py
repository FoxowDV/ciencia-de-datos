


if __name__ == "__main__":
    are_rotations = lambda s_1, s_2: sorted(s_1) == sorted(s_2) and s_2 in s_1 + s_1

    print("Escribe 2 cadenas de caracteres alfabéticos")

    cadena1 = ""
    cadena2 = ""

    while True:
        try:
            cadena1 = input("Primera cadena: ")
            if (" " in cadena1 or not cadena1.isalpha()):
                raise ValueError
            break
        except ValueError:
            print("La cadena escrita es invalida\n")

    while True:
        try:
            cadena2 = input("Segunda cadena: ")
            if (" " in cadena2 or not cadena2.isalpha() or len(cadena1) != len(cadena2)):
                raise ValueError
            break
        except ValueError:
            print("La cadena escrita es invalida\n")

    if are_rotations(cadena1, cadena2):
        print("Las cadenas son una traslación una de la otra\n")
    else:
        print("Las cadenas no son una traslación\n")


