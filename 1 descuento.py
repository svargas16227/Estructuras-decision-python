costo = float(input("Ingrese el costo del artículo: "))

if costo > 150000:
    descuent = costo * 0.05
    print(f"El descuento es: {descuent}")
else:
    print("No aplica descuento")