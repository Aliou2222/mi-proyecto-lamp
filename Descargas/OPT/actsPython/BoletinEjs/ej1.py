print("=== Calculadora con control de división ===")

num1 = int(input("Dame el primer número: "))
num2 = int(input("Dame el segundo número: "))

suma=num1 + num2
resta=num1 - num2
multiplicacion=num1 * num2

if num2 != 0:
    division=f"{num1 / num2:.2f}"
else:
    division="No se puede dividir entre 0"


print(f"Suma: {suma}, Resta: {resta}, Multiplicación: {multiplicacion}, División: {division}")
