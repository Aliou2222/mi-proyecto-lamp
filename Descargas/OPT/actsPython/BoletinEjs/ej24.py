print("=== Clasificación de edades ===")

edad = int(input("Introduce tu edad: "))

if edad < 13:
    categoria = "niño"
elif edad <= 17:
    categoria = "adolescente"
elif edad <= 64:
    categoria = "adulto"
else:
    categoria = "mayor"

print(f"Tienes {edad} años, categoría: {categoria}")