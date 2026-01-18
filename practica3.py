'''
Pedir un numero y mostrar la tabla de multiplicar del numero del que pusiste

7x1=7
7x2=14
....
'''
numero= int(input("Ingresa el numero: "))

for i in range(1, 11):
    resutado = numero * i
    print(numero, "x", i, "=", resutado)
