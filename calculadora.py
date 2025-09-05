def ejecutar():    
    while True:
        operacion = input("que operacion quiere realizar (+,-,*,/), salir: ")
        if operacion.lower() == "salir":
            break
        num1 = float(input("ingrese primer número: "))
        num2 = float(input("Ingrese segundo número: "))
        
        
        if operacion == "+":
            r=num1+num2
            print(f"la suma de {int(num1)} y {int(num2)} es {int(r)}")
        elif operacion == "-":
            if num1 < num2 :
                r=num2-num1
                print(f"la resta de {int(num2)} y {int(num1)} es {int(r)}")
            else:
                r=num1-num2
                print(f"la resta de {int(num1)} y {int(num2)} es {int(r)}")
        elif operacion == "*":
            r=num2*num1
            print(f"la multiplicacion de {int(num2)} y {int(num1)} es {r}")
        else:
            if num1 < num2 :
                r=num2/num1
                print(f"la division de {int(num2)} y {int(num1)} es {r}")
            else:
                r=num1/num2
                print(f"la division de {int(num1)} y {int(num2)} es {int(r)}")
