'''

realiza un programa que nos permita realizar las operaciones básicas 
+, -, *, / utilizandi una funcion para cada operación y pedir los dos 
parametros, lo primero que se visualizara sera el menu

1. Suma
2. Resta
3. Multiplicar
4. Dividir
5. salir
 
opcion:

despues de salir mstrar menu de nuevo
'''


import os

# ----- FUNCIONES -----

def funcion1(num1, num2):
    return num1 + num2


def funcion2(num1, num2):
    return num1 - num2


def funcion3(num1, num2):
    return num1 * num2


def funcion4(num1, num2):
    return num1 / num2


def main():

    opcion = 0

    while opcion != 5:

        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")

        opcion = int(input("Opción: "))

        if opcion >= 1 and opcion <= 4:

            num1 = float(input("Ingrese número 1: "))
            num2 = float(input("Ingrese número 2: "))

            if opcion == 1:
                resultado = funcion1(num1, num2)
            elif opcion == 2:
                resultado = funcion2(num1, num2)
            elif opcion == 3:
                resultado = funcion3(num1, num2)
            elif opcion == 4:
                resultado = funcion4(num1, num2)

            print("Resultado:", resultado)

        elif opcion == 5:
            print("Te saliste...")

        else:
            print("Opción incorrecta")

        input("Presiona ENTER para continuar...")
        os.system("cls")   # limpia pantalla (Windows)


if __name__ == "__main__":
 print("Ejecutando el modulo 05-funciones.py")
main()
