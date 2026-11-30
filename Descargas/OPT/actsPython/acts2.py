# precio=100
# iva=10
# descuento=10


# def precio_final (precio,descuento,iva):
#     return ((precio*(100-descuento)/100)*(1+iva/100))

# print(f"El resultado es: {precio_final(100,10,10):.2f}")

# -----------------------------------------------------------
# # de millas a kilómetros
# KMmilla = 1.61 

# milla = float(input("Introduce el número de millas: "))

# Km = (milla * 1) / KMmilla
# KMdecimal = round(Km, 2)

# print(f"{milla} millas equivalen a {KMdecimal} kilómetros")



# # de kilómetros a millas
# Millakm = 1.61

# kms = float(input("Introduce el número de kilómetros: "))

# millas = (kms * Millakm) / 1
# Millasdecimal = round(Km, 2)

# print(f"{kms} kilómetros equivalen a {Millasdecimal} millas")
# ------------------------------------------------------------

#------------------------------------------------------------
#cuenta y propina

# cuenta = 85.5
# propina = 15
# num_comensales = 4

# propinafinal = cuenta * (propina / 100)

# pago= cuenta + propinafinal

# pagoPersona = pago / num_comensales


# print(f"Cuenta: ", cuenta,"€")
# print(f"Propina (15%):", propina,"€")
# print(f"Total:", round(pago,2),"€")
# print(f"Por persona:", round(pagoPersona,2),"€")
#--------------------------------------------------------------

#-------------------------------------------------------------
#calcular imc: peso/(altura al cuadrado) + prueba if/elif/else

print("=== Calculadora de IMC ===")
# Solicitamos peso y altura (ambos llegan como FLOAT)
peso = float(input("Tu peso en kg: "))
altura = float(input("Tu altura en metros: "))

imc = peso / (altura ** 2)
imcdecimal = round(imc, 2)


if imcdecimal < 18.5:
    print("Bajo peso")
    calificacion = "Delgado"
elif imcdecimal <= 24.9:
    print("Adecuado")
    calificacion = "Aceptable"
elif imcdecimal <= 29.9:
    print("Sobrepeso")
    calificacion = "Sobrepeso"
elif imcdecimal >= 34.9:
    print("Obesidad grado 1")
    calificacion = "Obesidad"
elif imcdecimal >= 39.9:
    print("Obesidad grado 2")
    calificacion = "Obesidad"
elif imcdecimal >= 50:
    print("Obesidad grado 3")
    calificacion = "Obesidad"
else:
    print("Doble Obesidad Morbida")
    calificacion = "Obesidad Morbida"
print(f"Tu imc es: {calificacion}")






print(f"Tu IMC es: {imcdecimal} KG/M²")

#--------------------------------------------------------------








