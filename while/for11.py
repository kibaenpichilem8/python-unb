area_paredes = 0
for i in range(1):
    ancho = float(input("ancho (m): "))
    alto = float(input("alto (m): "))
    area_paredes = area_paredes + ancho * alto
# Puerta 
ancho = float(input("ancho puerta (m): "))
alto = float(input("alto puerta (m): "))
area_puerta = ancho * alto

area_total = area_paredes - area_puerta
print("Pintura", area_total / 3, "litros")

