import random

# ==========================================
# EJERCICIO 1: Media aritmética de una lista
# ==========================================
print("--- Ejercicio 1 ---")
numeros = [4.5, 3.8, 5.0, 2.9, 4.3]
media = sum(numeros) / len(numeros)
print(f"Lista: {numeros}")
print(f"La media aritmética es: {media:.2f}\n")


# ==========================================
# EJERCICIO 2: Búsqueda secuencial en un arreglo
# ==========================================
print("--- Ejercicio 2 ---")
arreglo = [15, 42, 8, 23, 4, 16]
valor_buscado = 23  # Puedes cambiarlo por int(input("Ingrese valor: "))
posicion = -1

for i in range(len(arreglo)):
    if arreglo[i] == valor_buscado:
        posicion = i
        break

if posicion != -1:
    print(f"El valor {valor_buscado} se encontró en la posición: {posicion}\n")
else:
    print(f"El valor {valor_buscado} no se encuentra en el arreglo.\n")


# ==========================================
# EJERCICIO 3: Contar elementos positivos
# ==========================================
print("--- Ejercicio 3 ---")
lista_3 = [-5, 12, 0, 8, -3, 25, 4]
positivos = 0
for elemento in lista_3:
    if elemento > 0:
        positivos += 1
print(f"Cantidad de elementos positivos: {positivos}\n")


# ==========================================
# EJERCICIO 4: Negativos, ceros y positivos
# ==========================================
print("--- Ejercicio 4 ---")
lista_4 = [-10, 0, 5, -2, 0, 14, 7, -1]
negativos = ceros = positivos = 0

for num in lista_4:
    if num < 0:
        negativos += 1
    elif num == 0:
        ceros += 1
    else:
        positivos += 1

print(f"Negativos: {negativos}, Ceros: {ceros}, Positivos: {positivos}\n")


# ==========================================
# EJERCICIO 5: Insertar en lista ordenada
# ==========================================
print("--- Ejercicio 5 ---")
lista_ordenada = [10, 20, 30, 40, 50]
nuevo = 35  # Puedes cambiarlo por int(input("Ingrese nuevo número: "))
indice = 0

while indice < len(lista_ordenada) and lista_ordenada[indice] < nuevo:
    indice += 1

lista_ordenada.insert(indice, nuevo)
print(f"Lista actualizada: {lista_ordenada}\n")


# ==========================================
# EJERCICIO 6: Suma de pares e impares
# ==========================================
print("--- Ejercicio 6 ---")
L = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
suma_pares = 0
suma_impares = 0

for num in L:
    if num % 2 == 0:
        suma_pares += num
    else:
        suma_impares += num

print(f"Suma de pares: {suma_pares}")
print(f"Suma de impares: {suma_impares}\n")


# ==========================================
# EJERCICIO 7: Temperaturas >= media
# ==========================================
print("--- Ejercicio 7 ---")
temperaturas = [18.5, 22.0, 19.8, 25.3, 17.4, 21.0]
media_temp = sum(temperaturas) / len(temperaturas)
mayores_iguales = sum(1 for t in temperaturas if t >= media_temp)

print(f"Media de temperaturas: {media_temp:.2f} °C")
print(f"Temperaturas mayores o iguales a la media: {mayores_iguales}\n")


# ==========================================
# EJERCICIO 8: Estaturas respecto a la media
# ==========================================
print("--- Ejercicio 8 ---")
estaturas = [1.65, 1.72, 1.58, 1.80, 1.69, 1.75, 1.60]
media_est = sum(estaturas) / len(estaturas)
mas_altos = sum(1 for e in estaturas if e > media_est)
mas_bajos = sum(1 for e in estaturas if e < media_est)

print(f"Estatura media: {media_est:.2f} m")
print(f"Más altos que la media: {mas_altos}")
print(f"Más bajos que la media: {mas_bajos}\n")


# ==========================================
# EJERCICIO 9: Separar pares e impares (50-100)
# ==========================================
print("--- Ejercicio 9 ---")
n = 10  # Cantidad de números
arreglo_9 = [random.randint(50, 100) for _ in range(n)]
pares = [num for num in arreglo_9 if num % 2 == 0]
impares = [num for num in arreglo_9 if num % 2 != 0]

print(f"Arreglo original: {arreglo_9}")
print(f"Números pares: {pares}")
print(f"Números impares: {impares}")