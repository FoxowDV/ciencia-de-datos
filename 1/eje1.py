
def main():
    nombre = input("Escribe nombre y apellido: ")

    estatura = ""
    while True:
        try: 
            estatura = float(input("Escribe la estatura: "))
            break
        except ValueError: 
            print("La estatura debe de ser un número valido!\n")

    edad = ""
    while True:
        try: 
            edad = int(input("Escribe la edad: "))
            break
        except ValueError: 
            print("La edad debe de ser un número valido!\n")

    print(f"Nombre: {nombre}")
    print(f"Estatura: {estatura}")
    print(f"Edad: {edad}")

    if (edad < 18):
        print(f"\n{nombre} es menor de edad!")
    else:
        print(f"\n{nombre} es mayor de edad!")

if __name__ == "__main__":
    main()
