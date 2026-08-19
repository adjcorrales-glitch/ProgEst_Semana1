# Solicitar datos del producto
producto = str(input("Ingresa el nombre del producto: "))
precio = int(input("Ingresa el precio del producto: "))
cantidad = int(input("Ingresa la cantidad: "))

# Calcular subtotal
subtotal = precio * cantidad

# Mostrar resumen
print("\n--- RESUMEN DE COMPRA ---")
print("Producto:", producto)
print("Precio:", precio)
print("Cantidad:", cantidad)
print("Subtotal:", subtotal)