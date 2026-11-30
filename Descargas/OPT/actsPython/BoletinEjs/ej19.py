print("=== Calculadora de IVA ===")

precio = float(input("Introduce el precio inicial: "))
iva = float(input("Introduce el porcentaje de IVA: "))

precio_final = precio * (1 + iva / 100)

print(f"Precio final con IVA: {precio_final:.2f}€")