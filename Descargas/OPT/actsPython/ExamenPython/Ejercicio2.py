
while True:
    print ("1.  Suma de dos números")
    print ("2.  Resta de dos números")
    print ("3.  Multiplicación de dos números")
    print ("4.  División de dos números")
    print ("5.  salir")

    eleccion = int((input("Selecciona una opción: ")))
    
    if eleccion == 1:

            num1 = float(input("num1: "))
            num2 = float(input("num2: "))

            suma = num1 + num2
            print ("===============================")
            print (f"{num1} + {num2} = {suma}")
            print ("===============================")
    elif eleccion == 2:

            num1 = float(input("num1: "))
            num2 = float(input("num2: "))
            
            resta = num1 - num2
            print ("===============================")
            print (f"{num1} - {num2} = {resta}")
            print ("===============================")
    elif eleccion == 3:

            num1 = float(input("num1: "))
            num2 = float(input("num2: "))
            
            mult = num1 * num2
            print ("===============================")
            print (f"{num1} * {num2} = {mult}")
            print ("===============================")
    elif eleccion == 4:

            num1 = float(input("num1: "))
            num2 = float(input("num2: "))
            
            div = num1 / num2
            print ("===============================")
            print (f"{num1} / {num2} = {div}")
            print ("===============================")
    elif eleccion == 5:
            break
    else:
            print ("")
            print ("Opción no válida")
            print ("")

          

