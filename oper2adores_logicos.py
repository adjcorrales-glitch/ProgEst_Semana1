# Pedir tres edades y evaluar condiciones lógicas
edad1 = int(input("Ingresa la primera edad: "))
edad2 = int(input("Ingresa la segunda edad: "))
edad3 = int(input("Ingresa la tercera edad: "))

# Evaluar si la primera edad es mayor que la segunda y mayor que la tercera
print(f"¿La primera edad ({edad1}) es mayor que la segunda ({edad2})? {edad1 > edad2}")
print(f"¿La primera edad ({edad1}) es mayor que la tercera ({edad3})? {edad1 > edad3}")
print(f"¿La primera edad es mayor que la segunda y mayor que la tercera? {edad1 > edad2 and edad1 > edad3}")

#evaluar qwue numero1 sea mayor o igual a numero3 y numero3 menor que numero2
print (f"¿La primera edad ({edad1}) es mayor o igual que la tercera ({edad3}) y la tercera ({edad3}) es menor que la segunda ({edad2})? {edad1 >= edad3 and edad3 < edad2}")
#negar que numero1 se mayor que numero2

#negar que numero1 sea mayor que numero2
print(f"¿La primera edad ({edad1}) no es mayor que la segunda ({edad2})? {not (edad1 > edad2)}")

#asignacio
number1 = 16
number1 += 14
number1 -= number2
print(f"El valor final de number1 es: {number1}")