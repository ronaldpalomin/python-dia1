
while True:
    operacion = input("a que desea convertir: (Fº /Kº/salir): ")

    if operacion.lower() == "salir":
        break
    elif operacion.lower() == "f":
        grados = float(input("Ingrese grados Cº a convertir: "))
        resultado = (grados * 1.8) + 32
        print(resultado, " Fº")
    elif operacion == "k":
        monto = float(input("Ingrese grados Cº a convertir: "))
        resultado = monto + 273.15
        print(resultado , " K")
    else:
        print("operacion incorrecta: ")
