i = 1
ceros = 0
positivos = 0
negativos = 0
while i <= 5:
    n = int(input("Ingrese un número entero: "))
    if n > 0:
        print("El número es positivo")
        positivos += 1
    elif n < 0:
        print("El número es negativo")
        negativos += 1
    else:
        print("El número es cero")
        ceros += 1
    i = i + 1
print(f'''
    Los numeros positivos son: {positivos}
    Los numeros negativos son: {negativos}
    Los numeros ceros son: {ceros}
''')