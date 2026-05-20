import numpy as np

o1 = None
o2 = None
o5 = None
o6 = None
o7 = None

def get_option(menu: list):
    while True:
        try:
            for item in menu:
                print(f"[{item[0]}] {item[1]}")

            val = float(input("Selecciona una opción: "))

            for item in menu:
                if val == item[0]:
                    return val
            raise ValueError
        except ValueError:
            print("ERROR: Seleccione una opcion valida\n")

def get_input_int(text: str):
    while True:
        try:
            val = float(input(text))
            return val
        except ValueError:
            print("ERROR: Escribe un número valido\n")

def main():
    state = "menu"
    while True:
        match state:
            case "menu":
                options = [(1, "Crear vector"), (2, "Crear matriz"), (3, "Operaciones"), (4, "Operaciones Especiales (Operaciones con número PI, funciones trigonométricas y Logartimo natura)"), (5, "Crear Matriz rectangular y cuadrada de ceros"), (6, "Crear Matriz rectangular y cuadrada de unos"), (7, "Crear Matriz Identidad"), (0, "Salir")]
                op1 = get_option(options)

                if op1 == 0:
                    exit()

                match op1:
                    case 1:
                        size = get_input_int("Escribe el tamaño del vector: ")
                        
                    case 2:
                        pass
                    case 3:
                        state = "operaciones"
                    case 4:
                        state = "especiales"
                    case 5:
                        pass
                    case 6:
                        pass
                    case 7:
                        pass
                    case _:
                        pass
            case "operaciones":
                options = [(1, "Suma"), (2, "Resta"), (3, "Multiplicación"), (4, "División"), (0, "Regresar")]
                op1 = get_option(options)
                if op1 == 0:
                    state = "menu"
                    continue
            case "especiales":
                pass



if __name__ == "__main__":
    main()

