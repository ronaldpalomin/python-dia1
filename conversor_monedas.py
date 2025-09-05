def ejecutar():
    dolar = 3.58
    euro = 4.20

    while True:
        operacion = input("que operacion desea realizar: (euros/dolares/salir): ")

        if operacion.lower() == "salir":
            break
        elif operacion.lower() == "dolares":
            monto = float(input("Ingrese monto a convertir: "))
            resultado = monto * dolar
            print(resultado)
        elif operacion == "euros":
            monto = float(input("Ingrese monto a convertir: "))
            resultado = monto * euro
            print(resultado)
        else:
            print("operacion incorrecta: ")

