num1=int(input("Ingrese el primer número:"))
num2=int(input("Ingrese el segundo número:"))
num3=int(input("Ingrese el tercer número:"))
num4=int(input("Ingrese el cuarto número:"))

mayor=num1

if num2 > mayor:
    mayor=num2

if num3 > mayor:
    mayor=num3

if num4 > mayor:
    mayor=num4

print("El mayor número es:", mayor)

