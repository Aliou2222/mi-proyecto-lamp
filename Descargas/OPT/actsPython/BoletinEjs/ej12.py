print("=== Suma de números pares hasta N ===")

n = int(input("Introduce un número N: "))
suma_pares = 0

for i in range(2, n + 1, 2):
    suma_pares += i

print(f"La suma de los números pares hasta {n} es {suma_pares}")