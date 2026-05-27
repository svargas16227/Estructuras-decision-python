valor= float(input("Ingrese el valor del artículo:"))

if valor > 150000:
    descuento = valor*0.05
else:
    descuento = 0

total = valor - descuento

print("Descuento: $", descuento)
print("Total a pagar: $", total)


