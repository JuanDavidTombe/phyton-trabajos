# ==========================================
# EJERCICIO 1: Perímetro de un triángulo
# ==========================================
def perimetro_triangulo(lado1, lado2, lado3):
    return lado1 + lado2 + lado3

print("--- Ejercicio 1 ---")
print(f"Perímetro: {perimetro_triangulo(5, 7, 10)}\n")


# ==========================================
# EJERCICIO 2: Área de un círculo
# ==========================================
def área_círculo(radio):
    pi = 3.1416
    return pi * (radio ** 2)

print("--- Ejercicio 2 ---")
print(f"Área del círculo (r=4): {área_círculo(4):.4f}\n")


# ==========================================
# EJERCICIO 3: Media de una lista de números
# ==========================================
def calcular_media(lista):
    if len(lista) == 0:
        return 0
    return sum(lista) / len(lista)

print("--- Ejercicio 3 ---")
print(f"Media: {calcular_media([10, 20, 30, 40, 50])}\n")


# ==========================================
# EJERCICIO 4: Producto de los elementos de una lista
# ==========================================
def producto_lista(lista):
    producto = 1
    for numero in lista:
        producto *= numero
    return producto

print("--- Ejercicio 4 ---")
print(f"Producto: {producto_lista([2, 3, 4, 5])}\n")


# ==========================================
# EJERCICIO 5: Lista solo con números impares
# ==========================================
def obtener_impares(lista):
    impares = []
    for numero in lista:
        if numero % 2 != 0:
            impares.append(numero)
    return impares

print("--- Ejercicio 5 ---")
print(f"Impares: {obtener_impares([1, 2, 3, 4, 5, 6, 7, 8, 9])}\n")


# ==========================================
# EJERCICIO 6: Mínimo y máximo simultáneamente
# ==========================================
def minimo_y_maximo(lista):
    minimo = lista[0]
    maximo = lista[0]
    for num in lista:
        if num < minimo:
            minimo = num
        if num > maximo:
            maximo = num
    return minimo, maximo

print("--- Ejercicio 6 ---")
menor, mayor = minimo_y_maximo([14, -3, 27, 8, 0, 19])
print(f"Mínimo: {menor}, Máximo: {mayor}\n")


# ==========================================
# EJERCICIO 7: Modificar lista duplicando valores
# ==========================================
def duplica(lista):
    for i in range(len(lista)):
        lista[i] = lista[i] * 2

print("--- Ejercicio 7 ---")
mi_lista = [1, 2, 3]
duplica(mi_lista)
print(f"Lista modificada: {mi_lista}\n")


# ==========================================
# EJERCICIO 8: Cadena más larga de una lista
# ==========================================
def cadena_mas_larga(lista_cadenas):
    mas_larga = lista_cadenas[0]
    for cadena in lista_cadenas:
        if len(cadena) > len(mas_larga):
            mas_larga = cadena
    return mas_larga

print("--- Ejercicio 8 ---")
print(f"Cadena más larga: {cadena_mas_larga(['Pepe', 'Juan', 'María', 'Ana'])}\n")


# ==========================================
# EJERCICIO 9: Elementos comunes sin repetir
# ==========================================
def elementos_comunes(lista1, lista2):
    comunes = []
    for elem in lista1:
        if elem in lista2 and elem not in comunes:
            comunes.append(elem)
    return comunes

print("--- Ejercicio 9 ---")
print(f"Elementos comunes: {elementos_comunes([1, 2, 1], [2, 3, 2, 4])}\n")


# ==========================================
# EJERCICIO 10: Nombres que empiezan por una letra
# ==========================================
def nombres_por_letra(lista_nombres, letra):
    resultado = []
    letra = letra.lower()
    for nombre in lista_nombres:
        if nombre.lower().startswith(letra):
            resultado.append(nombre)
    return resultado

print("--- Ejercicio 10 ---")
personas = ["Ana", "Andrés", "Carlos", "Alicia", "Pedro"]
print(f"Nombres que empiezan por 'a': {nombres_por_letra(personas, 'a')}")