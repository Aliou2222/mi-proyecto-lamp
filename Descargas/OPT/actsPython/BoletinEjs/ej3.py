print("=== Salario semanal con horas extra ===")

cobroHora = 15
horasJornada = float(input("Introduce las horas trabajadas esta semana: "))

if horasJornada <= 40:
    salarioTotal = horasJornada * cobroHora
else:
    horas_extra = horasJornada - 40
    salario_normal = 40 * cobroHora
    salario_extra = horas_extra * (cobroHora * 1.5)
    salarioTotal = salario_normal + salario_extra

print(f"Tu salario semanal es: {salarioTotal:.2f}€")