# def saludar():
#     print("¡Hola, bienvenido a Python!")
#     print("Espero que disfrutes aprendiendo")

# # Llamar a la función
# saludar()




# def ficha(nombre, apellidos, direccion, ciudad, telefono):
#     print("="*30)
#     print(f"Nombre: {nombre}")
#     print(f"Apellidos: {apellidos}")
#     print(f"Direccion: {direccion}")
#     print(f"Ciudad: {ciudad}")
#     print(f"Telefono: {telefono}")
#     print("="*30)

# # Llamar a la función
# # ficha("Aliou Laye", "Sene", "Avenida Maestro Serrano", "Valencia", "012345678")

# alumnos = [["Aliou Laye", "Sene", "Avenida Maestro Serrano", "Valencia", "012345678"],
#                ["Jaimito", "Perez", "calle colon", "Valencia", "123456789"]]

# for alumno in alumnos:
#     ficha(alumno[0], alumno[1], alumno[2], alumno[3], alumno[4])




# contador = 0 # Variable global
# def incrementar_contador():
#     global contador
#     contador += 1
#     print(f"Contador: {contador}")
# def mostrar_contador():
#     print(f"El valor actual es: {contador}")
# # Usar las funciones
#     incrementar_contador() # Contador: 1
#     incrementar_contador() # Contador: 2
#     mostrar_contador() # El valor actual es: 2



# Saldo = 0
# def abrir_cuenta(cantidad):
#     global Saldo
#     Saldo += cantidad
#     print(f"Nuevo saldo: {Saldo}")


# def sacar_dinero(cantidad):
#     global Saldo
#     if Saldo >= cantidad:
#         Saldo -= cantidad
#         print(f"Nuevo saldo: {Saldo}")
#     else:
#         print("Fondos insuficientes")

# def meter_dinero(cantidad):
#     global Saldo
#     if cantidad > 0:
#         Saldo += cantidad
#         print(f"Nuevo saldo: {Saldo}")
#     else:
#         print("La cantidad debe ser positiva")

# def mostrar_saldo():
#     global Saldo
#     print(f"Saldo actual: {Saldo}")


# abrir_cuenta(1000)
# mostrar_saldo()

# meter_dinero(200)
# sacar_dinero(100)
# mostrar_saldo()





# def sumar(num1, num2):
#     return num1 + num2
# def restar(num1, num2):
#     return num1 - num2
# def multiplicar(num1, num2):
#     return num1 * num2
# def division(num1, num2):
#     if num2 == 0:
#         return "Error: No se puede dividir por cero"
#     else:
#         return num1 / num2

# while True:

#     print ("1 para sumar")
#     print ("2 para restar")
#     print ("3 para multiplicar")
#     print ("4 para dividir")
#     print ("5 para salir")

#     operador = int(input("Dame el numero correspondiente a la operacion: "))

#     if operador == 5:
#             break

#     num1 = int(input("Dame el primer numero: "))
#     num2 = int(input("Dame el segundo numero: "))
   
#     if operador == 1:
#         resultado = sumar(num1, num2)
#         print(f"El resultado de la suma es: {resultado}")
#     elif operador == 2:
#         resultado = restar(num1, num2)
#         print(f"El resultado de la resta es: {resultado}")
#     elif operador == 3:
#         resultado = multiplicar(num1, num2)
#         print(f"El resultado de la multiplicación es: {resultado}")
#     elif operador == 4:
#         resultado = division(num1, num2)
#         print(f"El resultado de la división es: {resultado}")
#     else:
#         print("Operación no válida")
