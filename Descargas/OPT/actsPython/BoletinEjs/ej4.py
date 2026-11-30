print("=== Promedio ponderado de notas ===")

examen = int(input("Introduce la nota del examen: "))
practicas = int(input("Introduce las nota de las prácticas "))
participacion = int(input("Introduce la nota de participación "))

nota_final = (examen * 0.60) + (practicas * 0.30) + (participacion * 0.10)

print(f"Tu nota final es {nota_final:.2f}")