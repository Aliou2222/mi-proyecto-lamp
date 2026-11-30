# nombres = ["Ana", "Luis", "María", "Pedro"]
# print(nombres[0]) # "Ana"
# print(nombres[1]) # "Luis"
# print(nombres[2]) # "María"
# print(nombres[3]) # "Pedro"

# print(nombres[-1]) # "Pedro"
# print(nombres[-2]) # "María"
# print(nombres[-3]) # "Luis"
# print(nombres[-4]) # "Ana"



# frutas = ["manzana", "plátano", "naranja"]
# #Cambiar el segundo elemento
# frutas[1] = "fresa"
# print(frutas)
# # ["manzana", "fresa", "naranja"]

# del frutas[1] #borra el indice 1 de la lista de frutas
# print(frutas)

# frutas.remove("naranja") #borra el valor que le pongas de la lista
# print(frutas)

# ultima_fruta=frutas.pop() #muestra el ultimo valor de la lista
# print("última fruta",ultima_fruta)


# numeros=[15,5,7,2]
# #----------------
# # suma=sum(numeros)
# # print (suma)
# #-----------------
# j=1
# for i in numeros:
#     print(j,i)
#     j+=1
# #--------------------
# suma=0
# for i in numeros:
#     suma+=i
# print(f"El resultado de sumar {numeros} es {suma}")



# numeros = []

# while True:
#     num=int(input("Introduce num: "))
#     if num!=0:
#         numeros.append(num)
#     else:
#         break
#     print(f"Lista: {numeros}")



numeros = [32, 15, 88, 66, 48, 21, 45]

for index, value in enumerate(numeros):
    print(f"{index+1} elemento -->{value}")