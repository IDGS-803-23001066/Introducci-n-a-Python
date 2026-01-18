
"""

operación de multiplicación de a x b utilizando sumas 

a=3
b=4
salida: 3+3+3+3=12
"""

a=3
b=4
r = 0
mult = ""
x = 0

while x < b:
    r += a
    mult += str(a)
    if x < b - 1:
        mult += "+"
    x += 1

print(mult + "=" + str(r))