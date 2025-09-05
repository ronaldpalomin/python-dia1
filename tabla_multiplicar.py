#pedir un numero y mostrar su tabla de multiplicar del 1 al 10
numero = int(input("ingresa numero: "))
contador = 1
while contador < 11:
    mul= numero * contador
    print(f"{numero} * {contador} = {mul}")
    contador +=1 