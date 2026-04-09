consumo = int(input("Ingrese consumo (GB): "))
costo = consumo * 400
recargo = 0

if consumo > 40:
    recargo = costo * 0.06

print("Consumo:", consumo)
print("Recargo:", recargo)
print("Total", costo + recargo)

