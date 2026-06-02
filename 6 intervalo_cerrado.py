x   = int(input("Ingrese el número x: "))
min = int(input("Ingrese el valor mínimo del intervalo: "))
max = int(input("Ingrese el valor máximo del intervalo: "))

if x >= min and x <= max:
    print(x, "está DENTRO del intervalo")
else:
    print(x, "está FUERA del intervalo")