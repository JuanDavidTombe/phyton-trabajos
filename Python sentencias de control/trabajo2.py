# EJERCICIO 1: Mayor de dos números
num1, num2 = 15, 20

print("--- Ejercicio 1 ---")
if num1 > num2:
    print(f"El mayor es: {num1}\n")
else:
    print(f"El mayor es: {num2}\n")

# EJERCICIO 2: Mayor de tres números
a, b, c = 10, 35, 20

print("--- Ejercicio 2 ---")
if a >= b and a >= c:
    print(f"El mayor es: {a}\n")
elif b >= a and b >= c:
    print(f"El mayor es: {b}\n")
else:
    print(f"El mayor es: {c}\n")

# EJERCICIO 3: Deducir si es par
variable = 14

print("--- Ejercicio 3 ---")
if variable % 2 == 0:
    print(f"El número {variable} es par.\n")
else:
    print(f"El número {variable} es impar.\n")

# EJERCICIO 4: Nota Alta o Baja
nota = 105

print("--- Ejercicio 4 ---")
if nota > 100:
    print("Alta\n")
else:
    print("Baja\n")

# EJERCICIO 5: Tipo de ángulo
angulo = 90

print("--- Ejercicio 5 ---")
if angulo < 90:
    print("El ángulo es agudo.\n")
elif angulo == 90:
    print("El ángulo es recto.\n")
else:
    print("El ángulo es obtuso.\n")

# EJERCICIO 6: Sumar enteros del 1 al 100
suma_1_100 = 0
for i in range(1, 101):
    suma_1_100 += i

print("--- Ejercicio 6 ---")
print(f"La suma de los números del 1 al 100 es: {suma_1_100}\n")

# EJERCICIO 7: Cuadrados del 1 al 20
print("--- Ejercicio 7 ---")
for i in range(1, 21):
    print(f"Cuadrado de {i}: {i**2}")
print()

# EJERCICIO 8: 30 primeras potencias de 4
print("--- Ejercicio 8 ---")
for i in range(1, 31):
    print(f"4 elevado a {i} = {4**i}")
print()

# EJERCICIO 9: Sumar los m primeros pares
m = 30
suma_pares = 0
for i in range(1, m + 1):
    suma_pares += (i * 2)

print("--- Ejercicio 9 ---")
print(f"La suma de los primeros {m} números pares es: {suma_pares}\n")


# EJERCICIO 10: Múltiplos de 5 menores que 36

entrada = 36

print("--- Ejercicio 10 ---")
print("Salida:", end=" ")
for i in range(5, entrada, 5):
    print(i, end=" ")
print("\n\n")


# EJERCICIO 11: 10 primeros pares y sus cubos
print("--- Ejercicio 11 ---")
for i in range(1, 11):
    par = i * 2
    cubo = par ** 3
    print(f"{par} - {cubo}")