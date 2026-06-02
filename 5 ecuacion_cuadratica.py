a = float(input("Ingrese el valor de a: "))
b = float(input("Ingrese el valor de b: "))
c = float(input("Ingrese el valor de c: "))

raz = b**2 - 4*a*c

if a != 0 and raz >= 0:
    print("La ecuación SÍ tiene solución")
else:
    print("La ecuación NO tiene solución")