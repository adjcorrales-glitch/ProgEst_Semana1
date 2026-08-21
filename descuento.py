#Solicita el precio de un producto y el porcentaje de descuento. Calcula y muestra el descuento aplicado y el precio final.
precio = float(input("Ingresa el precio del producto: "))
descuento = float(input("Ingresa el porcentaje de descuento: "))

descuento_aplicado = precio * (descuento / 100)
precio_final = precio - descuento_aplicado

print("El descuento aplicado es:", descuento_aplicado)
print("El precio final es:", precio_final)