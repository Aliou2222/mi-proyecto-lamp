print("=== Media y desviación simple ===")
num1 = float(input("Introduce el primer número: "))
num2 = float(input("Introduce el segundo número: "))
num3 = float(input("Introduce el tercer número: "))

media = (num1 + num2 + num3) / 3
desviacion = (abs(num1 - media) + abs(num2 - media) + abs(num3 - media)) / 3

print(f"Media: {media:.2f} | Desviación simple: {desviacion:.2f}")