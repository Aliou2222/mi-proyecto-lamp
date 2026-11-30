print("=== Cálculo del IMC ===")

peso = float(input("Introduce tu peso en kg: "))
altura = float(input("Introduce tu altura (m): "))

imc = peso / (altura ** 2)

if imc < 18.5:
    rango = "Bajo peso"
elif imc < 25:
    rango = "Peso normal"
elif imc < 30:
    rango = "Sobrepeso"
else:
    rango = "Obesidad"

print(f"Tu IMC es {imc:.2f} | {rango}")
