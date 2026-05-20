import numpy as np

def get_option(menu: list):
    while True:
        try:
            print("")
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

 
def build_matrix(rows: int, cols: int, name: str) -> np.ndarray:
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
 
 
def cholesky():
    print("\n--- DESCOMPOSICIÓN DE CHOLESKY ---")
    print("La matriz debe ser cuadrada, simétrica y definida positiva.\n")
 
    n = get_input_int("Tamaño de la matriz (n x n): ")
    A = build_matrix(n, n, "A")
 
    try:
        L = np.linalg.cholesky(A)
        print(f"\nMatriz L (triangular inferior):")
        print(L)
    except np.linalg.LinAlgError:
        print("\nERROR: La matriz no es simétrica definida positiva.")

def svd():
    print("\n--- SINGULAR VALUE DECOMPOSITION (SVD) ---\n")
 
    m = get_input_int("Número de filas: ")
    n = get_input_int("Número de columnas: ")
    A = build_matrix(m, n, "A")
 
    U, S, Vt = np.linalg.svd(A)
 
    print(f"\nMatriz U:")
    print(U)
    print(f"\nValores singulares (σ):")
    print(S)
    print(f"\nMatriz V^T:")
    print(Vt)
 
 
def kronecker():
    print("\n--- PRODUCTO DE KRONECKER ---\n")
 
    print("Matriz A:")
    m1 = get_input_int("  Número de filas: ")
    n1 = get_input_int("  Número de columnas: ")
    A = build_matrix(m1, n1, "A")
 
    print("\nMatriz B:")
    m2 = get_input_int("  Número de filas: ")
    n2 = get_input_int("  Número de columnas: ")
    B = build_matrix(m2, n2, "B")
 
    K = np.kron(A, B)
    print(f"\nProducto de Kronecker (A ⊗ B):")
    print(K)
 
 
def pinv():
    print("\n--- PSEUDO-INVERSA DE MOORE-PENROSE ---\n")
 
    m = get_input_int("Número de filas: ")
    n = get_input_int("Número de columnas: ")
    A = build_matrix(m, n, "A")
 
    A_pinv = np.linalg.pinv(A)
    print(f"\nPseudo-inversa de A:")
    print(A_pinv)
 
 
def cond():
    print("\n--- NÚMERO DE CONDICIÓN ---\n")
 
    m = get_input_int("Número de filas: ")
    n = get_input_int("Número de columnas: ")
    A = build_matrix(m, n, "A")
 
    c = np.linalg.cond(A)
    print(f"\nNúmero de condición de A: {c}")

def determinante():
    print("\n--- DETERMINANTE ---")
    print("La matriz debe ser cuadrada.\n")
 
    n = get_input_int("Tamaño de la matriz (n x n): ")
    A = build_matrix(n, n, "A")
 
    det = np.linalg.det(A)
    print(f"\nDeterminante de A: {det}")


def main():
    while True:
        options = [
                (1, "Cholesky"), 
                (2, "Singular Value Decomposition"), 
                (3, "Kronecker"), 
                (4, "Matriz pseudo-inversa de Moore-Penrose "), 
                (5, "Condición de una matriz"), 
                (6, "Condición de una matriz"), 
                (0, "Salir"), 
            ]
        op1 = get_option(options)

        if op1 == 0:
            exit()

        match op1:
            case 1:
                cholesky()
            case 2:
                svd()
            case 3:
                kronecker()
            case 4:
                pinv()
            case 5:
                cond()
            case 6:
                determinante()

if __name__ == "__main__":
    main()

