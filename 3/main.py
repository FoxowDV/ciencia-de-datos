import numpy as np

def get_option(menu: list):
    while True:
        try:
            for item in menu:
                print(f"[{item[0]}] {item[1]}")

            val = int(input("\nSelecciona una opción: "))

            for item in menu:
                if val == item[0]:
                    return val
            raise ValueError
        except ValueError:
            print("ERROR: Seleccione una opcion valida\n")

def get_input_int(text: str):
    while True:
        try:
            val = int(input(text))
            return val
        except ValueError:
            print("ERROR: Escribe un número valido\n")

def get_input_float(text: str):
    while True:
        try:
            val = float(input(text))
            return val
        except ValueError:
            print("ERROR: Escribe un número valido\n")

def main():
    arrays: list[np.ndarray | None | int] = [None, None, None, None, None, None]
    state = "menu"
    while True:
        match state:
            case "menu":
                options = [
                        (1, "Crear vector"), 
                        (2, "Crear matriz"), 
                        (3, "Operaciones (suma, resta, multiplicacion, division entera)"), 
                        (4, "Operaciones Especiales (Operaciones con número PI, funciones trigonométricas y Logaritmo natural)"), 
                        (5, "Crear Matriz rectangular y cuadrada de ceros"), 
                        (6, "Crear Matriz rectangular y cuadrada de unos"), 
                        (7, "Crear Matriz Identidad"), 
                        (0, "Salir")
                    ]
                op1 = get_option(options)

                if op1 == 0:
                    exit()

                match op1:
                    case 1:
                        size = get_input_int("Escribe el tamaño del vector: ")
                        if size <= 0:
                            print("ERROR: El tamaño debe ser mayor a 0\n")
                            continue
                        arrays[0] = np.arange(size)
                        for i in range(0, size):
                            arrays[0][i] = get_input_int(f"Selecciona el valor del elemento [{i}]: ")

                        print("Vector creado correctamente:")
                        print(arrays[0])
                        print("\n")

                    case 2:
                        row = get_input_int("Escribe el número de filas de la matriz: ")
                        col = get_input_int("Escribe el número de columnas de la matriz: ")
                        if row <= 0 or col <= 0:
                            print("ERROR: Las dimensiones deben ser mayores a 0\n")
                            continue
                        arrays[1] = np.zeros((row, col), dtype=int)
                        for i in range(0, row):
                            for j in range(0, col):
                                arrays[1][i][j] = get_input_int(f"Selecciona el valor del elemento [{i}][{j}]: ")

                        print("Matriz creada correctamente:")
                        print(arrays[1])
                        print("\n")
                    case 3:
                        state = "operaciones"
                    case 4:
                        state = "especiales"
                    case 5:
                        row = get_input_int("Escribe el número de filas de la matriz: ")
                        col = get_input_int("Escribe el número de columnas de la matriz: ")
                        if row <= 0 or col <= 0:
                            print("ERROR: Las dimensiones deben ser mayores a 0\n")
                            continue
                        arrays[2] = np.zeros((row, col), dtype=int)

                        print("Matriz creada correctamente:")
                        print(arrays[2])
                        print("\n")
                    case 6:
                        row = get_input_int("Escribe el número de filas de la matriz: ")
                        col = get_input_int("Escribe el número de columnas de la matriz: ")
                        if row <= 0 or col <= 0:
                            print("ERROR: Las dimensiones deben ser mayores a 0\n")
                            continue
                        arrays[3] = np.ones((row, col), dtype=int)

                        print("Matriz creada correctamente:")
                        print(arrays[3])
                        print("\n")
                    case 7:
                        row = get_input_int("Escribe el tamaño de la matriz identidad: ")
                        if row <= 0:
                            print("ERROR: El tamaño debe ser mayor a 0\n")
                            continue
                        arrays[4] = np.diag(np.ones((row), dtype=int))

                        print("Matriz creada correctamente:")
                        print(arrays[4])
                        print("\n")
                    case _:
                        pass

            case "operaciones":
                options = [
                        (1, "Suma"), 
                        (2, "Resta"), 
                        (3, "Multiplicación"), 
                        (4, "División entera"), 
                        (0, "Regresar")
                    ]
                op1 = get_option(options)
                if op1 == 0:
                    state = "menu"
                    continue

                print("Selecciona el operando izquierdo")
                leftOptions = [
                        (1, "Vector"), 
                        (2, "Matriz"), 
                        (3, "Matriz de ceros"), 
                        (4, "Matriz de unos"), 
                        (5, "Matriz identidad")
                    ]
                left = get_option(leftOptions)

                if arrays[left - 1] is None:
                    print(f"ERROR: {leftOptions[left-1][1]} no ha sido creado aún\n")
                    state = "menu"
                    continue

                print("Selecciona el operando derecho")
                rightOptions = [
                        (1, "Vector"), 
                        (2, "Matriz"), 
                        (3, "Matriz de ceros"), 
                        (4, "Matriz de unos"), 
                        (5, "Matriz identidad"), 
                        (6, "Escalar")
                    ]
                right = get_option(rightOptions)

                if right != 6:
                    if arrays[right - 1] is None:
                        print(f"ERROR: {rightOptions[right-1][1]} no ha sido creado aún\n")
                        state = "menu"
                        continue
                else:
                    arrays[5] = get_input_int("Valor del escalar: ")

                try:
                    match op1:
                        case 1:
                            result = arrays[left-1] + arrays[right-1]
                            print(f"\n{arrays[left-1]} + {arrays[right-1]} =")
                            print(result)
                        case 2:
                            result = arrays[left-1] - arrays[right-1]
                            print(f"\n{arrays[left-1]} - {arrays[right-1]} =")
                            print(result)
                        case 3:
                            result = arrays[left-1] * arrays[right-1]
                            print(f"\n{arrays[left-1]} * {arrays[right-1]} =")
                            print(result)
                        case 4:
                            if isinstance(arrays[right-1], np.ndarray) and np.any(arrays[right-1] == 0):
                                print("ERROR: División por cero detectada\n")
                                state = "menu"
                                continue
                            if isinstance(arrays[right-1], int) and arrays[right-1] == 0:
                                print("ERROR: División por cero detectada\n")
                                state = "menu"
                                continue
                            result = arrays[left-1] // arrays[right-1]
                            print(f"\n{arrays[left-1]} // {arrays[right-1]} =")
                            print(result)
                except ValueError:
                    print("ERROR: Las dimensiones de los operandos no son compatibles\n")

                print("\n")
                state = "menu"

            case "especiales":
                options = [
                    (1, "Multiplicar por PI"),
                    (2, "Dividir por PI"),
                    (3, "Seno (sin)"),
                    (4, "Coseno (cos)"),
                    (5, "Tangente (tan)"),
                    (6, "Arcoseno (arcsin)"),
                    (7, "Arcocoseno (arccos)"),
                    (8, "Arcotangente (arctan)"),
                    (9, "Logaritmo natural (ln)"),
                    (0, "Regresar")
                ]
                op1 = get_option(options)

                if op1 == 0:
                    state = "menu"
                    continue

                print("Selecciona el operando")
                leftOptions = [
                        (1, "Vector"), 
                        (2, "Matriz"), 
                        (3, "Matriz de ceros"), 
                        (4, "Matriz de unos"), 
                        (5, "Matriz identidad"), 
                        (6, "Escalar")
                    ]
                sel = get_option(leftOptions)

                if sel != 6:
                    if arrays[sel - 1] is None:
                        print(f"ERROR: {leftOptions[sel-1][1]} no ha sido creado aún\n")
                        state = "menu"
                        continue
                    operand = arrays[sel - 1]
                else:
                    operand = get_input_float("Valor del escalar: ")

                try:
                    match op1:
                        case 1:
                            result = operand * np.pi
                            print(f"\n{operand} * PI =")
                            print(result)
                        case 2:
                            result = operand / np.pi
                            print(f"\n{operand} / PI =")
                            print(result)
                        case 3:
                            result = np.sin(operand)
                            print(f"\nsin({operand}) =")
                            print(result)
                        case 4:
                            result = np.cos(operand)
                            print(f"\ncos({operand}) =")
                            print(result)
                        case 5:
                            result = np.tan(operand)
                            print(f"\ntan({operand}) =")
                            print(result)
                        case 6:
                            result = np.arcsin(operand)
                            print(f"\narcsin({operand}) =")
                            print(result)
                        case 7:
                            result = np.arccos(operand)
                            print(f"\narccos({operand}) =")
                            print(result)
                        case 8:
                            result = np.arctan(operand)
                            print(f"\narctan({operand}) =")
                            print(result)
                        case 9:
                            if isinstance(operand, (int, float)):
                                if operand <= 0:
                                    print("ERROR: El logaritmo natural no está definido para valores <= 0\n")
                                    state = "menu"
                                    continue
                            elif isinstance(operand, np.ndarray) and np.any(operand <= 0):
                                print("ERROR: El logaritmo natural no está definido para valores <= 0\n")
                                state = "menu"
                                continue
                            result = np.log(operand)
                            print(f"\nln({operand}) =")
                            print(result)
                except Exception as e:
                    print(f"ERROR: Operación no válida - {e}\n")

                print("\n")
                state = "menu"


if __name__ == "__main__":
    main()
