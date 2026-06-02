# Ingreso de datos
genero = input("Género del aspirante (M/F): ").upper()
estado_civil = input("Estado civil del aspirante (S/C/V/D/U): ").upper()
estatura = float(input("Estatura del aspirante: "))
edad = int(input("Edad del aspirante: "))

# Verificar si es Soltero (S)
if estado_civil == "S":
    # Simulación del 'Segun' usando if/elif
    if genero == "F":
        if estatura > 1.60 and edad >= 25:
            print("Sí es apto")
        else:
            print("No es Apto")
            
    elif genero == "M":
        # Nota: Mantiene la lógica original (edad >= 18 and edad <= 14)
        if estatura > 1.65 and edad >= 18 and edad <= 14:
            print("Es apto")
        else:
            print("No es Apto")
    else:
        print("")
else:
    print("No es Apto")