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
 
 
def eigenvalores():
    print("EIGENVALORES  λ")
    print("La matriz debe ser cuadrada.\n")
 
    n = get_input_int("Tamaño de la matriz (n x n): ")
    mode = get_matrix_mode()
    A = build_matrix(n, n, "A", mode)
 
    valores, _ = np.linalg.eig(A)
 
    print(f"\nEigenvalores de A:")
    for i, v in enumerate(valores):
        print(f"  λ{i+1} = {v}")


def eigenvectores():
    print("EIGENVECTORES  v")
    print("La matriz debe ser cuadrada.\n")
 
    n = get_input_int("Tamaño de la matriz (n x n): ")
    mode = get_matrix_mode()
    A = build_matrix(n, n, "A", mode)
 
    _, vectores = np.linalg.eig(A)
 
    print(f"\nEigenvectores de A:")
    for i in range(vectores.shape[1]):
        print(f"  v{i+1} = {vectores[:, i]}") 


def eigen_completo():
    print("EIGENVALORES Y EIGENVECTORES")
    print("La matriz debe ser cuadrada.\n")
 
    n = get_input_int("Tamaño de la matriz (n x n): ")
    mode = get_matrix_mode()
    A = build_matrix(n, n, "A", mode)
 
    valores, vectores = np.linalg.eig(A)
 
    print(f"\nResultados:")
    for i in range(len(valores)):
        print(f"\n  λ{i+1} = {valores[i]}")
        print(f"  v{i+1} = {vectores[:, i]}")

def main():
    while True:
        options = [
                (1, "Eigenvalores"), 
                (2, "Eigenvectores"), 
                (3, "Eigenvalores y Eigenvectores"), 
                (0, "Salir"), 
            ]
        op1 = get_option(options)

        if op1 == 0:
            exit()

        match op1:
            case 1:
                eigenvalores()
            case 2:
                eigenvectores()
            case 3:
                eigen_completo()

if __name__ == "__main__":
    main()

