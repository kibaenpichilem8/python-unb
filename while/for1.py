area_paredes = area1 + area2 + area3 + area4
# Puerta
ancho = float(input("ancho puerta (m): "))
alto = float(input("alto puerta (m): "))
area_puerta = ancho * alto

area total = area_paredes - area_puerta
print("pintura", area_total / 3 "litros")
