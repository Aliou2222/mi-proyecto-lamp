
print("Introduce números, para terminar introduce un 0")
numeros = []
while True:
    numero = int(input("Introduce nº :"))
    if numero == 0:
        break
    numeros.append(numero)

print()

pares = [x for x in numeros]
sum = sum(pares)
print (f"{pares}")
print(f"Suma de los nº pares {pares} es {sum}.")

