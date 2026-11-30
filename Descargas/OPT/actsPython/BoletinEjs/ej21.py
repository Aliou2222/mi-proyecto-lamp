print("=== Comparador de tres números ===")

n1 = float(input("Introduce el primer número: "))
n2 = float(input("Introduce el segundo número: "))
n3 = float(input("Introduce el tercer número: "))

mayor = max(n1, n2, n3)
menor = min(n1, n2, n3)

print(f"El mayor es {mayor:g}, el menor es {menor:g}")