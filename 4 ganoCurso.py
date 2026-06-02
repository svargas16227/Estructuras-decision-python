t1 = float(input("Ingrese la nota del trabajo 1: "))
t2 = float(input("Ingrese la nota del trabajo 2: "))
t3 = float(input("Ingrese la nota del trabajo 3: "))
t4 = float(input("Ingrese la nota del trabajo 4: "))
t5 = float(input("Ingrese la nota del trabajo 5: "))

definitiva = (t1 + t2 + t3 + t4 + t5) / 5

print("La nota definitiva es: ", definitiva)

if definitiva > 3.5:
    print("El estudiante GANÓ el curso")
else:
    print("El estudiante PERDIÓ el curso")