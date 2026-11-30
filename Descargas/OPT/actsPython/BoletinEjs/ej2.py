print("=== Conversión de euros a dólares y libras ===")

euroDolar = 1.07
euroLibra = 0.85

num = int(input("Dame una cantidad de euros: "))

dolares = (num * euroDolar) / 1
libras = (num * euroLibra) / 1

print(f"{num:.2f}€ equivalen a {dolares:.2f}$ o {libras:.2f}£")
