def ejecutar():
    #ejercicio 8 :contador de caracteres
    frase = input("Ingrese un palabra o frase: ")

    contador = 0
    for caracter in frase:
        if caracter != " " : 
            contador += 1

    print(f"la frase tiene {contador} caracteres")