
'''
pedir al usuario que ingrese 20 numeros repetidos y sin repetir
los almacene en una lista y luego muestre la lista ordenada de menor a mayor, 
tambien nos diga cuantos son repetidos y cuantas veces se repitieron
separarlos entre pareales e impares

[5.3,2,8,5,3,2,1,4,7,9,6,5,3,2,1,0,4,6,8,9]

pares: [2,8,4,6,]

impares: [5,3,1,7,9]

'''


numeros= []

for i in range(20):
    n = int(input(f"Ingrese el número {i + 1}: "))
    numeros.append(n)

# 2. Mostrar la lista original
print("\nLista original:")
print(numeros)

# 3. Lista ordenada
ordenada = sorted(numeros)
print("\nLista ordenada de menor a mayor:")
print(ordenada)

# 4. Contar números repetidos
print("\nNúmeros repetidos:")
repetidos = {}

for n in numeros:
    if n in repetidos:
        repetidos[n] += 1
    else:
        repetidos[n] = 1

for n, cantidad in repetidos.items():
    if cantidad > 1:
        print(f"{n} se repite {cantidad} veces")