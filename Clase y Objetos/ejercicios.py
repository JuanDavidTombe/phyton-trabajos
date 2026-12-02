import math

# ==========================================
# EJERCICIO 1: Clase Número (Cuadrado y Cubo)
# ==========================================
class PotenciasNumero:
    def __init__(self, numero=0):
        self.numero = numero

    def leer_numero(self):
        self.numero = float(input("Ingrese un número: "))

    def calcular_cuadrado(self):
        return self.numero ** 2

    def calcular_cubo(self):
        return self.numero ** 3

    def mostrar_resultados(self):
        print(f"Número: {self.numero}")
        print(f"Cuadrado: {self.calcular_cuadrado()}")
        print(f"Cubo: {self.calcular_cubo()}")

print("--- Ejercicio 1 ---")
obj = PotenciasNumero(4)
obj.mostrar_resultados()
print()


# ==========================================
# EJERCICIO 2: Clase Círculo (Área)
# ==========================================
class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):
        return math.pi * (self.radio ** 2)

    def imprimir_area(self):
        print(f"Radio: {self.radio} -> Área del círculo: {self.calcular_area():.4f}")

print("--- Ejercicio 2 ---")
c = Circulo(5)
c.imprimir_area()
print()


# ==========================================
# EJERCICIO 3: Clase Calculadora
# ==========================================
class Calculadora:
    def __init__(self, num1=0, num2=0):
        self.num1 = num1
        self.num2 = num2

    def leer_numeros(self):
        self.num1 = float(input("Ingrese el primer número: "))
        self.num2 = float(input("Ingrese el segundo número: "))

    def sumar(self):
        return self.num1 + self.num2

    def restar(self):
        return self.num1 - self.num2

    def multiplicar(self):
        return self.num1 * self.num2

    def dividir(self):
        if self.num2 == 0:
            return "Error: No se puede dividir entre cero"
        return self.num1 / self.num2

    def mostrar_operaciones(self):
        print(f"Suma: {self.sumar()}")
        print(f"Resta: {self.restar()}")
        print(f"Producto: {self.multiplicar()}")
        print(f"División: {self.dividir()}")

print("--- Ejercicio 3 ---")
calc = Calculadora(12, 4)
calc.mostrar_operaciones()
print()


# ==========================================
# EJERCICIO 4: Clase Persona (con Profesión)
# ==========================================
class Persona:
    def __init__(self, nombre="Sin definir", fecha_nacimiento="01/01/2000", profesion="Sin profesión"):
        self.__nombre = nombre
        self.__fecha_nacimiento = fecha_nacimiento
        self.__profesion = profesion

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        self.__nombre = valor

    @property
    def fecha_nacimiento(self):
        return self.__fecha_nacimiento

    @fecha_nacimiento.setter
    def fecha_nacimiento(self, valor):
        self.__fecha_nacimiento = valor

    @property
    def profesion(self):
        return self.__profesion

    @profesion.setter
    def profesion(self, valor):
        self.__profesion = valor

    def visualizar(self):
        print(f"Nombre: {self.__nombre}")
        print(f"Fecha de nacimiento: {self.__fecha_nacimiento}")
        print(f"Profesión: {self.__profesion}")

print("--- Ejercicio 4 ---")
p1 = Persona()
p1.nombre = "Laura Gómez"
p1.fecha_nacimiento = "15/04/1998"
p1.profesion = "Desarrolladora de Software"
p1.visualizar()
print()


# ==========================================
# EJERCICIO 5: Clase Persona (con Año de Graduación)
# ==========================================
class Persona:
    def __init__(self, nombre="Sin definir", fecha_nacimiento="01/01/2000", anio_graduacion=2025):
        self.__nombre = nombre
        self.__fecha_nacimiento = fecha_nacimiento
        self.__anio_graduacion = anio_graduacion

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        self.__nombre = valor

    @property
    def fecha_nacimiento(self):
        return self.__fecha_nacimiento

    @fecha_nacimiento.setter
    def fecha_nacimiento(self, valor):
        self.__fecha_nacimiento = valor

    @property
    def anio_graduacion(self):
        return self.__anio_graduacion

    @anio_graduacion.setter
    def anio_graduacion(self, valor):
        self.__anio_graduacion = valor

    def visualizar(self):
        print(f"Nombre: {self.__nombre}")
        print(f"Fecha de nacimiento: {self.__fecha_nacimiento}")
        print(f"Año de graduación: {self.__anio_graduacion}")

print("--- Ejercicio 5 ---")
p2 = Persona("Carlos Ruiz", "22/09/1999", 2024)
p2.visualizar()
print()


# ==========================================
# EJERCICIO 6: Clase Hora
# ==========================================
class Hora:
    def __init__(self, horas=0, minutos=0, segundos=0):
        self.__horas = int(horas) % 24
        self.__minutos = int(minutos) % 60
        self.__segundos = int(segundos) % 60

    @property
    def horas(self):
        return self.__horas

    @horas.setter
    def horas(self, valor):
        self.__horas = int(valor) % 24

    @property
    def minutos(self):
        return self.__minutos

    @minutos.setter
    def minutos(self, valor):
        self.__minutos = int(valor) % 60

    @property
    def segundos(self):
        return self.__segundos

    @segundos.setter
    def segundos(self, valor):
        self.__segundos = int(valor) % 60

    def avanzar(self, horas=0, minutos=0, segundos=0):
        total_seg = self.__segundos + int(segundos)
        self.__segundos = total_seg % 60
        extra_min = total_seg // 60

        total_min = self.__minutos + int(minutos) + extra_min
        self.__minutos = total_min % 60
        extra_hor = total_min // 60

        self.__horas = (self.__horas + int(horas) + extra_hor) % 24

    def poner_a_cero(self):
        self.__horas = 0
        self.__minutos = 0
        self.__segundos = 0

    def visualizar(self):
        print(f"{self.__horas:02d}:{self.__minutos:02d}:{self.__segundos:02d}")

print("--- Ejercicio 6 ---")
reloj = Hora(23, 59, 50)
reloj.visualizar()
reloj.avanzar(segundos=15)
reloj.visualizar()
reloj.poner_a_cero()
reloj.visualizar()
print()


# ==========================================
# EJERCICIO 7: Clase Lista con Tipo y Capacidad
# ==========================================
class Lista:
    def __init__(self, tipo_elemento, capacidad=5):
        self.__tipo = tipo_elemento
        self.__capacidad = capacidad
        self.__elementos = []

    def esta_vacia(self):
        return len(self.__elementos) == 0

    def esta_llena(self):
        return len(self.__elementos) >= self.__capacidad

    def anadir(self, elemento):
        if self.esta_llena():
            print("Error: La lista está llena.")
            return False
        if not isinstance(elemento, self.__tipo):
            print(f"Error: Solo se permiten elementos de tipo {self.__tipo.__name__}.")
            return False
        self.__elementos.append(elemento)
        return True

    def recorrer_y_aplicar(self, accion):
        for i in range(len(self.__elementos)):
            self.__elementos[i] = accion(self.__elementos[i])

    def mostrar(self):
        print(self.__elementos)

print("--- Ejercicio 7 ---")
mi_lista = Lista(int, capacidad=3)
print("¿Vacía?:", mi_lista.esta_vacia())
mi_lista.anadir(10)
mi_lista.anadir(20)
mi_lista.anadir("texto")  # Rechazado por tipo
mi_lista.anadir(30)
print("¿Llena?:", mi_lista.esta_llena())
mi_lista.recorrer_y_aplicar(lambda x: x * 2)
mi_lista.mostrar()