opcion = 0
while opcion != 3:
    print("\nMenu")
    print("1. Cafeteria")
    print("2. Internet")
    print("3. PC")
    opcion = input("Seleccione una opcion (1-2-3): ")

if opcion == "1":
    print("Cafeteria")

elif opcion == "2":
    consumo = int(input("Ingrese consumo (GB): "))
    costo = consumo * 400
    recargo = 0

    if consumo > 40:
        recargo = costo * 0.06

    print("Consumo:", consumo)
    print("Recargo:", recargo)
    print("Total", costo + recargo)

elif opcion == "3":
    horas = float(input("Horas pc utilizadas"))
    valor_hora = int(input("ingrese valor por hora: "))
    pago = horas * valor_hora
    recargo = 0
    if horas > 4:
        recargo = pago * 0.08

    print("Horas", horas)
    print("pago", pago)
    print("recargo", recargo)
    print("Pago final:", pago + recargo)

else :
    print("Opcion no valida")

