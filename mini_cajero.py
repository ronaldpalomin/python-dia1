def ejecutar():
    def consultar_saldo(saldo):
        print(f"tienes S/. {saldo}")

    def depositar_dinero(saldo):
        dinero = float(input("Ingrese dinero a depositar: "))
        nuevo_saldo = saldo + dinero
        print(f"tu nuevo saldo es {nuevo_saldo}")
        return nuevo_saldo

    def retirar_dinero(saldo):
        retiro= float(input("Ingrese dinero a retirar: "))
        nuevo_saldo = saldo - retiro
        print(f"tu nuevo saldo es S/.{nuevo_saldo}")
        return nuevo_saldo

    saldo = 1000
    while True:
        print("\t === Cajero Automatico === \t")
        print("1. Consultar Saldo")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        print("4. Salir")


        operacion = input("Ingrese numero de la operacion a realizar: ")

        if operacion == "1":
            consultar_saldo(saldo)
        elif operacion == "2":
            saldo = depositar_dinero(saldo)
        elif operacion == "3":
            saldo =retirar_dinero(saldo)
        elif operacion == "4":
            break
        else:
            print("Ingrese un numero valido")
