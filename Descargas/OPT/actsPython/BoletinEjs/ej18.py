print("=== Suma de una lista de números ===")

cantidad = int(input("¿Cuántos números quieres introducir?: "))
suma_total = 0

for i in range(cantidad):
    num = float(input(f"Introduce el número {i + 1}: "))
    suma_total += num

print(f"La suma total es {suma_total:g}")