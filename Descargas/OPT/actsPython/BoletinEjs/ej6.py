print("=== Descuento progresivo ===")

precio = float(input("Introduce el precio del producto: "))

if precio > 100:
    porcentaje = 10
else:
    porcentaje = 5

precio_final = precio * (1 - porcentaje / 100)

print(f"Precio final: {precio_final:.2f}€ (descuento aplicado: {porcentaje}%)")