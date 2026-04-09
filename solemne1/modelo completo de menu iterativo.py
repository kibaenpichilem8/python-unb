opcion = 0
while opcion != 4:
    print("\nMenu principal")
    print("1. Biblioteca")
    print("2. Internet")
    print("3. Cibercafe")
    print("4. Salir")

    opcion = int(input("Ingrese una opcion: "))

    if opcion == 1:
        suma_dias = 0
        suma_pagos = 0
        cont_infantil = 0
        cont_novela = 0
        cont_academico = 0

        for i in range(10):
            print("\nPrestamo", i + 1)
            tipo = int(input("Tipo de libro (1. Infantil, 2. Novela, 3. Academico): "))
            dias = int(input("Dias de prestamo: "))

            if tipo == 1:
                costo_base = 1000
                cont_infantil = cont_infantil + 1
            elif tipo == 2:
                costo_base = 1500
                cont_novela = cont_novela + 1
            elif tipo == 3:
                costo_base = 2000
                cont_academico = cont_academico + 1

            recargo = 0
            if dias >= 3 and dias <= 5:
                recargo = costo_base * 0.05
            elif dias >= 6 and dias <= 10:
                recargo = costo_base * 0.08
            elif dias > 10:
                recargo = costo_base * 0.12

            pago = costo_base + recargo

            suma_dias = suma_dias + dias
            suma_pagos = suma_pagos + pago

Promedio_dias = suma_dias / 10
Promedio_pagos = suma_pagos / 10

print("\n--- RESULTADOS BIBLIOTECA ---")
print("Promedio Dias", promedio_dias)
print("Promedio Pagos", promedio_pagos)
print("Infantil", cont_infantil)
print("Novela", cont_novela)
print("Academico", cont_academico)

elif opcion == 2:
    gb = float(input("Ingrese GB consumidos: "))
    costo = gb * 350
    recargo = 0

     if gb > 100:
    recargo = costo * 0.10
    elif gb > 50:
    recargo = costo * 0.05

    total = costo + recargo

    print("consumo:", gb)
    print("recargo:", recargo)
    print("total a pagar:", total)

elif opcion == 3:
    horas = int(input("Ingrese horas de uso: "))
    costo = horas * 5000
    recargo = 0

    if horas > 5:
        recargo = costo * 0.15
    elif horas > 2:
        recargo = costo * 0.10

    total = costo + recargo

    print("Horas de uso:", horas)
    print("Recargo:", recargo)
    print("Total a pagar:", total)

elif opcion == 4:
    print("Saliendo del programa...")

else:
    print("Opcion no valida, por favor ingrese una opcion del 1 al 4.")
