print("=== Conversión de días a semanas y días ===")

total_dias = int(input("Introduce una cantidad de días: "))

semanas = total_dias // 7
dias_restantes = total_dias % 7

print(f"{total_dias} días son {semanas} semanas y {dias_restantes} días")