print("=== Conversión de temperaturas ===")

celsius = float(input("Introduce la temperatura: "))

fahrenheit = (celsius * 9 / 5) + 32
kelvin = celsius + 273.15

print(f"{celsius:.2f}°C = {fahrenheit:.2f}°F = {kelvin:.2f}K")