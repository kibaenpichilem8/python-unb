opcion = 0
while opcion != 2:
    print("\nMenu")
    print("1. Saludar")
    print("2. Salir")
    opcion = int(input("Ingrese una opcion: "))

    if opcion == 1:
        print("Hola, bienvenido")
    elif opcion == 2:
        print("vuelva pronto")
    else:
        print("Opcion no valida")