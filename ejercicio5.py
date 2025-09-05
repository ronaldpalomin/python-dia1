#ejercicio 5 : Mayor de 3 numeros 
#pedimos al usuario 3 numeros
print("Ingresa 3 números\n")
n1 = int(input("Ingresa primer número: "))
n2 = int(input("Ingresa segundo número: "))
n3 = int(input("Ingresa tercer número: "))

if n1 < n2 < n3 :
    print(f"el numero mayor es {n3}")
elif n1< n3 < n2 :
    print(f"el numero mayor es {n2}")
else:
    print(f"el numero mayor es {n1}")

