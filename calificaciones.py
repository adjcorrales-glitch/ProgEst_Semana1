#Lee tres calificaciones decimales, calcula el promedio y muéstralo con dos cifras decimales.
calificacion1 = float(input("Ingresa la primera calificación: "))
calificacion2 = float(input("Ingresa la segunda calificación: "))
calificacion3 = float(input("Ingresa la tercera calificación: "))

promedio = (calificacion1 + calificacion2 + calificacion3) / 3

print(f"El promedio es: {promedio:}")