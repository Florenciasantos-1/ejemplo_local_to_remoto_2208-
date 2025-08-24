#4) Crear un programa que pida al usuario el radio de un círculo 
# e imprima por pantalla su área y su perímetro.

radio = input("Ingrese el valor del radio: ")
radio = float(radio)
pi = 3.1416

perimetro = 2 * pi * radio
area = pi * radio * radio

print(f"El valor de area es {area}, y el valor del perimetro es {perimetro}")
