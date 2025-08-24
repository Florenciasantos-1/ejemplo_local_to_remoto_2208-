#5) Crear un programa que pida al usuario una cantidad de segundos 
# e imprima por pantalla a cuántas horas equivale

segundos = input("Ingrese la cantidad de segundos que sea convertir a horas: ")
segundos = int(segundos)

# 1 hora ------ 60 minutos.
# 1 minuto -----60 segundos.
# 60 * 60 = 3600 segundos

horas = segundos / 3600

print(f"{segundos} segundos, equivalen a {horas} horas.")