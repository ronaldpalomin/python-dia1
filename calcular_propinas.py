def ejecutar(): 
    #calculadora de propinas
    monto = float(input("Ingrese el monto a pagar: "))
    porcentaje = float(input("Ingrese el porcentaje de propina: "))

    #Total a pagar
    propina = monto * ( porcentaje/100)
    total = monto + propina
    print(f"El total a pagar es S/. {total}")