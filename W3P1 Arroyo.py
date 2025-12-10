# Nombre del archivo: W3P1 Arroyo
# Nombre del autor: Carlos Arroyo Torres
# fecha: 06/11/2025
# Descripción: Completar actividad 3.3:Utilizar las estructuras de decisión.
# Escribir un programa de ordenes de compra para obtener los costos totales de compra.

# Se solicitan datos de entrada al usuario y se manejan excepciones para asegurar la entrada de datos enteros y positivos.
while True:
    try:
        boxesBreakfastBlend = int(input("Introduce el numero de cajas deseadas de Té Breakfast Blend: "))
        if boxesBreakfastBlend < 0:
            print("Por favor ingresa un número entero positivo.")
            continue
        break
    except ValueError:
        print("Entrada invalida. Debes ingresar un número entero.")

while True:
    try:
        boxesManzanilla = int(input("Introduce el numero de cajas deseadas de Té Manzanilla: "))
        if boxesManzanilla < 0:
            print("Por favor ingresa un número entero positivo.")
            continue
        break
    except ValueError:
        print("Entrada invalida. Debes ingresar un número entero.")

while True:
    try:
        boxesEarlGrey = int(input("Introduce el numero de cajas deseadas de Té Earl Grey: "))
        if boxesEarlGrey < 0:
            print("Por favor ingresa un número entero positivo.")
            continue
        break
    except ValueError:
        print("Entrada invalida. Debes ingresar un número entero.")

while True:
    try:
        boxesChai = int(input("Introduce el numero de cajas deseadas de Té Chai: "))
        if boxesChai < 0:
            print("Por favor ingresa un número entero positivo.")
            continue
        break
    except ValueError:
        print("Entrada invalida. Debes ingresar un número entero.")

# Se inicializa variable para número total de cajas
totalBoxes = boxesBreakfastBlend + boxesManzanilla + boxesEarlGrey + boxesChai

# Se imprimen datos de entrada de encabezado de orden de compra
print("\n" + "=" * 60)
print("MILLER TEA COMPANY".center(60))
print("Su información de confirmación de pedido está a continuación".center(60))
print("=" * 60 + "\n")

# Se imprimen valores ingresados por cada número de cajas
print("\t" + f"Chai Tea ordered: {boxesChai}")
print("\t" + f"Breakfast Blend Tea ordered: {boxesBreakfastBlend}")
print("\t" + f"Manzanilla Tea ordered: {boxesManzanilla}")
print("\t" + f"Earl Grey Tea ordered: {boxesEarlGrey}" + "\n")
print("\t" + f"Total boxes of Tea ordered: {totalBoxes}" + "\n")

# Se imprime monto a pagar dependiendo del número de cajas solicitadas
subTotal = None
if totalBoxes > 10:
    subTotal = totalBoxes * 4.95
    print("\t" + f"subtotal of ordered: ${subTotal:.2f}")
elif totalBoxes >= 6 and totalBoxes <= 10:
    subTotal = totalBoxes * 5.95
    print("\t" + f"subtotal of ordered: ${subTotal:.2f}")
else:
    subTotal = totalBoxes * 6.95
    print("\t" + f"subtotal of ordered: ${subTotal:.2f}")

# Se realizan los calculos de taxes
taxRate = 0.05
salesTax = round(subTotal * taxRate, 2)
totalWithTax = subTotal + salesTax
print("\t" + f"Sales tax rate: {taxRate * 100}%")
print("\t" + f"Sales tax: ${salesTax}")
print("\t" + f"Total of order with tax: ${totalWithTax:.2f}")

# se determina el cargo de embarque dependiendo del gasto total
shippingCharge = None
if totalWithTax >= 50:
    shippingCharge = 0.0
    print("\t" + f"Shipping: ${shippingCharge:.2f}" + "\n")
elif totalWithTax >= 40 and totalWithTax < 50:
    shippingCharge = 1.0
    print("\t" + f"Shipping: ${shippingCharge:.2f}" + "\n")
elif totalWithTax >= 20 and totalWithTax < 40:
    shippingCharge = 1.5
    print("\t" + f"Shipping: ${shippingCharge:.2f}" + "\n")
else:
    shippingCharge = 2.0
    print("\t" + f"Shipping: ${shippingCharge:.2f}" + "\n")

# Se imprime el valor total a pagar
print("\t" + f"TOTAL OF ORDER WITH TAX AND SHIPPING: ${round(totalWithTax + shippingCharge,2)}")
