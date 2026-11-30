print("=== Formateo de nombre completo ===")

nombre = input("Introduce tu nombre: ").strip().title()
apellidos = input("Introduce tus apellidos: ").strip().title()

print(f"{apellidos}, {nombre}")