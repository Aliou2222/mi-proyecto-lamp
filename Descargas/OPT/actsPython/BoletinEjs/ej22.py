print("=== Interés compuesto ===")

capital = float(input("Introduce el capital: "))
tasa = float(input("Introduce la tasa de interés anual (%): "))
anios = int(input("Introduce el número de años: "))

for _ in range(anios):
    capital = capital * (1 + tasa / 100)

print(f"Capital final tras {anios} años: {capital:.2f}€")