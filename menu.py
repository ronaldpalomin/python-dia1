import calculadora
import calcular_propinas
import conversor_monedas
import contador_caracteres
import mini_cajero

while True:
    print("\n=== Menú Principal ===")
    print("1. calculadora")
    print("2. Calculadora propinas")
    print("3. Conversor de monedas")
    print("4. contador Caracteres")
    print("5. Cajero automático")
    print("6. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        calculadora.ejecutar()
    elif opcion == "2":
        calcular_propinas.ejecutar()
    elif opcion == "3":
        conversor_monedas.ejecutar()
    elif opcion == "4":
        contador_caracteres.ejecutar()
    elif opcion == "5":
        mini_cajero.ejecutar()
    elif opcion == "6":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida, intenta de nuevo.")
