# temperatura = 35

# if temperatura > 30:
#     print("Hace calor")
#     print("Mejor quedarse en casa")

# print("Programa terminado")



# edad = int(input("Tu edad: "))

# if edad >= 18:
#     print("Eres mayor de edad")
#     print("Puedes votar")
# else:
#     print("Eres menor de edad")
#     print("No puedes votar aún")

# print("Gracias por usar el programa")



# nota = float(input("Introduce tu nota: "))

# if nota >= 9:
#     print("Sobresaliente")
#     calificacion = "Excelente"
# elif nota >= 7:
#     print("Notable")
#     calificacion = "Muy bien"
# elif nota >= 5:
#     print("Aprobado")
#     calificacion = "Suficiente"
# else:
#     print("Suspenso")
#     calificacion = "Necesitas mejorar"

# print(f"Tu calificación es: {calificacion}")



# contraseña_correcta = "python123"
# intento = ""

# while intento != contraseña_correcta:
#     intento = input("Introduce la contraseña: ")
#     if intento != contraseña_correcta:
#         print("Contraseña incorrecta. Intenta de nuevo.")

# print("¡Acceso concedido!")



# print("Introduce números (0 para terminar):")
# numero = int(input("Número: "))

# while numero != 0:
#     print(f"Has introducido: {numero}")
#     numero = int(input("Número: "))

# print("Programa terminado")



# while True:
#     print("1 para SUMAR")
#     print("2 para RESTAR")
#     print("3 para MULTIPLICAR")
#     print("4 para DIVIDIR")
#     print("5 para SALIR")
#     numero = int(input("Numero: "))
#     print(f"Has introducido: {numero}")

#     if numero == 5:
#         break
# else:
#     print("Programa terminado")



# import random
# numero_secreto = random.randint(1, 100)
# adivinado = False

# print("¡Adivina el número secreto entre 1 y 100!")

# while not adivinado:
#     intento = int(input("Tu intento: "))

#     if intento < numero_secreto:
#         print("Demasiado bajo. Intenta con un número mayor.")
#     elif intento > numero_secreto:
#         print("Demasiado alto. Intenta con un número menor.")
#     else:
#         print("¡Felicidades! Has adivinado el número secreto.")
#         adivinado = True




# for i in range(1,10,2):
#     print(f"Iteración {i}")
#     print("HOLA")

# for i in range(10,-1,-2):
#     print(f"Iteración {i}")
#     print("HOLA")
    
# for letra in "Python":
#     print(letra) # P, y, t, h, o, n
    
# for fruta in ["manzana", "pera"]:
#     print(fruta)
    
# import time 
# for i in range(1, 6):
#     print(f"{i} Mississippi")
#     time.sleep(1)

for i in range(1, 11):
    if i % 2 == 1:
        continue
    print(i)

print("Bucle terminado")