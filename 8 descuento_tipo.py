costo = float(input("Ingrese el costo del artículo: "))

print("Textil = 1")
print("Electrodoméstico = 2")
print("Elementos de cocina = 3")
print("Video juego = 4")
print("Ingrese el tipo de artículo:")
tipo = int(input())

if tipo == 1:
    descuento = costo * 0
    print("Descuento (0%): ", descuento)
elif tipo == 2:
    descuento = costo * 0.037
    print("Descuento (3.7%): ", descuento)
elif tipo == 3:
    descuento = costo * 0.042
    print("Descuento (4.2%): ", descuento)
elif tipo == 4:
    descuento = costo * 0.078
    print("Descuento (7.8%): ", descuento)
else:
    print("Tipo de artículo no válido")