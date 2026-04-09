print("¡Bienvenido!")

precio = int(input("Ingrese el precio del producto: "))
monto_pagado = int(input("Ingrese el monto con el que pagó: "))

if monto_pagado < precio:
    faltante = precio - monto_pagado
    print(f"No alcanza el dinero. Faltan {faltante} pesos.")
else:
    vuelto = monto_pagado - precio
    resto = vuelto

    denominaciones = [
        (20000, "billete(s) de 20.000"),
        (10000, "billete(s) de 10.000"),
        (5000, "billete(s) de 5.000"),
        (2000, "billete(s) de 2.000"),
        (1000, "billete(s) de 1.000"),
        (500, "moneda(s) de 500"),
        (100, "moneda(s) de 100"),
        (50, "moneda(s) de 50"),
        (10, "moneda(s) de 10"),
    ]

    print(f"\nSu vuelto es de {vuelto} pesos:")

    if vuelto == 0:
        print("No hay vuelto para entregar.")
    else:
        for valor, nombre in denominaciones:
            cantidad = resto // valor
            if cantidad > 0:
                print(f"- {cantidad} {nombre}")
                resto %= valor

        if resto > 0:
            print(f"Quedan {resto} pesos que no se pueden representar con estas denominaciones.")
