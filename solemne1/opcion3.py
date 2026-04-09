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

