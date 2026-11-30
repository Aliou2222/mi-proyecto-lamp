print("=== Edad en años, meses y días ===")

total_dias = int(input("Introduce tu edad en días: "))

anios = total_dias // 365
resto_dias = total_dias % 365
meses = resto_dias // 30
dias = resto_dias % 30

print(f"Tienes {anios} años, {meses} meses y {dias} días aproximadamente.")