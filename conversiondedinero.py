#Solicita una cantidad en dólares y una tasa de cambio. Calcula y muestra cuánto representa esa cantidad en córdobas.
dolares = float(input("Ingresa la cantidad en dólares: "))
tasa_cambio = float(input("Ingresa la tasa de cambio (1 dólar = ? córdobas): "))

cordobas = dolares * tasa_cambio
print("La cantidad en córdobas es:", cordobas)