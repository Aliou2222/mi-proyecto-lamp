print("=== Tabla de multiplicar ===")

numero = int(input("Introduce un número entero: "))

for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")