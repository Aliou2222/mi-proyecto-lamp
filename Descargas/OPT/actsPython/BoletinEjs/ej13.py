import random

print("=== Juego de adivinar un número ===")

numero_secreto = random.randint(1, 20)
adivinado = False

for intento in range(1, 6):
    suposicion = int(input(f"Intento {intento}/5 - Adivina el número (1-20): "))
    
    if suposicion < numero_secreto:
        print("Demasiado bajo")
    elif suposicion > numero_secreto:
        print("Demasiado alto")
    else:
        print("¡Correcto! Has adivinado el número.")
        adivinado = True
        break

if not adivinado:
    print(f"Sin intentos. El número era {numero_secreto}.")