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


def get_matrix_mode():
    mode_menu = [
        (1, "Generar aleatoriamente"),
        (2, "Ingresar manualmente"),
    ]
    return get_option(mode_menu)
 
 
def build_matrix(rows: int, cols: int, name: str, mode: int) -> np.ndarray:
    if mode == 1:
        M = np.random.randint(1, 10, size=(rows, cols))
        print(f"\nMatriz {name} generada ({rows}x{cols}):")
        print(M)
        return M
    else:
        print(f"\nIngresa los elementos de la matriz {name} ({rows}x{cols}):")
        data = []
        for i in range(rows):
            row = []
            for j in range(cols):
                val = get_input_float(f"  [{i+1},{j+1}]: ")
                row.append(val)
            data.append(row)
        M = np.array(data)
        print(f"\nMatriz {name}:")
        print(M)
        return M
 
 
def suma_matrices():
    print("SUMA DE MATRICES  (C = A + B)")
    print("Ambas matrices deben ser del mismo tamaño.\n")
 
    rows = get_input_int("Filas (m): ")
    cols = get_input_int("Columnas (n): ")
    mode = get_matrix_mode()
 
    A = build_matrix(rows, cols, "A", mode)
    B = build_matrix(rows, cols, "B", mode)
 
    C = np.add(A, B)
 
    print(f"\nC = A + B:")
    print(C)
 
 
def producto_escalar():
    print("PRODUCTO ESCALAR (C = r · A)\n")
 
    rows = get_input_int("Filas (m): ")
    cols = get_input_int("Columnas (n): ")
    mode = get_matrix_mode()
 
    A = build_matrix(rows, cols, "A", mode)
    r = get_input_float("\nEscalar (r): ")
 
    C = np.multiply(r, A)
 
    print(f"\nC = {r} · A:")
    print(C)
 
 
def transpuesta():
    print("TRANSPUESTA  (AT)\n")
 
    rows = get_input_int("Filas (m): ")
    cols = get_input_int("Columnas (n): ")
    mode = get_matrix_mode()
 
    A = build_matrix(rows, cols, "A", mode)
 
    AT = np.transpose(A)
 
    print(f"\nAT:")
    print(AT)
 
 
def producto_vectorial():
    print("PRODUCTO PUNTO VECTORIAL (a · b)")
    print("Opera sobre dos vectores del mismo tamaño.\n")
 
    n = get_input_int("Longitud de los vectores (n): ")
    mode = get_matrix_mode()
 
    a = build_matrix(1, n, "a", mode).flatten()
    b = build_matrix(1, n, "b", mode).flatten()
 
    resultado = np.dot(a, b)
 
    print(f"\na . b:")
    print(resultado)
 
 
def multiplicacion_matrices():
    print("MULTIPLICACIÓN DE MATRICES  (C = A x B)")
    print("n columnas de A debe coincidir con el m de filas de B.\n")
 
    print("Tamaño de A (m x p):")
    m = get_input_int("Filas de A (m): ")
    p = get_input_int("Columnas de A / Filas de B (p): ")
    n = get_input_int(f"Columnas de B (n): ")
    mode = get_matrix_mode()
 
    A = build_matrix(m, p, "A", mode)
    B = build_matrix(p, n, "B", mode)
 
    C = np.dot(A, B)
 
    print(f"\nC = A x B:")
    print(C)


def main():
    while True:
        options = [
                (1, "Suma de matrices"), 
                (2, "Producto escalar"), 
                (3, "Transpuesta"), 
                (4, "Producto vectorial"), 
                (5, "Multiplicación de matrices"), 
                (0, "Salir"), 
            ]
        op1 = get_option(options)

        if op1 == 0:
            exit()

        match op1:
            case 1:
                suma_matrices()
            case 2:
                producto_escalar()
            case 3:
                transpuesta()
            case 4:
                producto_vectorial()
            case 5:
                multiplicacion_matrices()

if __name__ == "__main__":
    main()

