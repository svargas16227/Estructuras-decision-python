opcion= input("Ingrese un caracter")
match opcion:
    case "a" | "A":
        print("Android")

    case "i" | "I":
        print("iOS")

    case _:
        print("Opción inválida")