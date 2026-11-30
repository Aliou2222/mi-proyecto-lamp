print("=== Contador de vocales ===")

texto = input("Introduce un texto: ").lower()
vocales = "aeiouáéíóú"
contador = 0

for letra in texto:
    if letra in vocales:
        contador += 1

print(f"El texto contiene {contador} vocales")