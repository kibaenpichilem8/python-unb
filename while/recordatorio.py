nombre = input("Ingrese su nombre: ").lower()
edad = int(input("Ingrese su edad: "))
apellido = input("Ingrese su apellido: ").lower()
if nombre == "Esteban":
    if apellido == "Paredes":
        print("Que bien", nombre.title(), apellido.title())
    else:
        print("lo siento pense que eras Esteban Paredes")
else:
    print("nombre incorrecto")

print("hola", nombre)
print("tu edad es", edad)
