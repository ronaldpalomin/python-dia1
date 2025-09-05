#calcular edad actual
import datetime
f_nacimiento = int(input("Ingresa tu año de nacimiento: " ))
ahora = datetime.datetime.now()
edad = ahora.year - f_nacimiento
print(f"tu edad es {edad}")