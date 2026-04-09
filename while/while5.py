opcion = ""
while opcion != "4":
    print("-------------------------------\nMenu")
    print("1. Saludar")
    print("2. Despedirse")
    print("3. Contar un chiste")
    print("4. Salir")
    opcion = input("Ingrese una opción: ")
    if opcion == "1":
        print("Hola, ¿cómo estás?")
    elif opcion == "2":
        print("chao amigo, nos vemos enseguida")
    elif opcion == "3":
        print(f'''
Que le dijo un techo a otro techo?
¡Techo de menos!
''')
    elif opcion == "4":
        print("Saliendo del programa...")
    else:
        print("Opción no válida")