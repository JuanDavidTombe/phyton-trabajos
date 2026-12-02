import math

# ==========================================
# EJERCICIO 1: Jerarquía Deportes
# ==========================================
class Deportes:
    def __init__(self, nombre, num_jugadores):
        self.nombre = nombre
        self.num_jugadores = num_jugadores

    def mostrar_info(self):
        print(f"Deporte: {self.nombre} | Jugadores por equipo: {self.num_jugadores}")

    def jugar(self):
        print(f"Jugando {self.nombre}...")

class Futbol(Deportes):
    def __init__(self):
        super().__init__("Fútbol", 11)

    def jugar(self):
        print("Fútbol: Se juega principalmente con los pies para anotar goles.")

class Baloncesto(Deportes):
    def __init__(self):
        super().__init__("Baloncesto", 5)

    def jugar(self):
        print("Baloncesto: Se encesta el balón en el aro usando las manos.")

class Volley_Ball(Deportes):
    def __init__(self):
        super().__init__("Voleibol", 6)

    def jugar(self):
        print("Voleibol: Se pasa el balón por encima de la red sin que toque el suelo.")

print("--- Ejercicio 1 ---")
for deporte in [Futbol(), Baloncesto(), Volley_Ball()]:
    deporte.mostrar_info()
    deporte.jugar()
print()


# ==========================================
# EJERCICIO 2: Clase Figura y derivadas
# ==========================================
class Figura:
    def area(self):
        raise NotImplementedError("Este método debe ser implementado por la subclase.")

    def perimetro(self):
        raise NotImplementedError("Este método debe ser implementado por la subclase.")

class CirculoFigura(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * (self.radio ** 2)

    def perimetro(self):
        return 2 * math.pi * self.radio

class CuadradoFigura(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado ** 2

    def perimetro(self):
        return 4 * self.lado

class RectanguloFigura(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

print("--- Ejercicio 2 ---")
for f in [CirculoFigura(5), CuadradoFigura(4), RectanguloFigura(6, 3)]:
    print(f"{type(f).__name__} -> Área: {f.area():.2f} | Perímetro: {f.perimetro():.2f}")
print()


# ==========================================
# EJERCICIO 3: Jerarquía de animales (4 niveles)
# ==========================================
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def respirar(self):
        print(f"{self.nombre} respira oxígeno.")

class Vertebrado(Animal):
    def tiene_columna(self):
        print(f"{self.nombre} posee columna vertebral.")

class Mamifero(Vertebrado):
    def amamantar(self):
        print(f"{self.nombre} pertenece a los mamíferos.")

class Canino(Mamifero):
    def olfatear(self):
        print(f"{self.nombre} tiene un olfato muy desarrollado.")

class PastorAleman(Canino):
    def proteger(self):
        print(f"{self.nombre} (Pastor Alemán) está cuidando el hogar.")

print("--- Ejercicio 3 ---")
rex = PastorAleman("Rex")
rex.respirar()
rex.tiene_columna()
rex.amamantar()
rex.olfatear()
rex.proteger()
print()


# ==========================================
# EJERCICIO 4: Cuadrilatero y Polimorfismo
# ==========================================
class Cuadrilatero:
    def __init__(self, base, altura):
        self.Base = base
        self.Altura = altura

    def CalculaArea(self):
        return self.Base * self.Altura

class Cuadrado(Cuadrilatero):
    def __init__(self, lado):
        super().__init__(lado, lado)

    def CalculaArea(self):
        return self.Base ** 2

class Rectangulo(Cuadrilatero):
    def __init__(self, base, altura):
        super().__init__(base, altura)

class Trapezoide(Cuadrilatero):
    def __init__(self, base_mayor, base_menor, altura):
        super().__init__(base_mayor, altura)
        self.BaseMenor = base_menor

    def CalculaArea(self):
        return ((self.Base + self.BaseMenor) * self.Altura) / 2

def mostrar_area(figura_polimorfica):
    print(f"{type(figura_polimorfica).__name__} -> Área: {figura_polimorfica.CalculaArea()}")

print("--- Ejercicio 4 ---")
for obj in [Cuadrado(5), Rectangulo(8, 4), Trapezoide(10, 6, 4)]:
    mostrar_area(obj)
print()


# ==========================================
# EJERCICIO 5: Punto y Circulo con distancia()
# ==========================================
class Punto:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def distancia(self, otro_punto):
        return ((otro_punto.x - self.x) ** 2 + (otro_punto.y - self.y) ** 2) ** 0.5

    def mostrar(self):
        print(f"Punto({self.x}, {self.y})")

class CirculoPunto(Punto):
    def __init__(self, x, y, radio):
        super().__init__(x, y)
        self.radio = radio

    def area(self):
        return math.pi * (self.radio ** 2)

    def mostrar(self):
        print(f"Círculo con centro en ({self.x}, {self.y}) y radio = {self.radio}")

print("--- Ejercicio 5 ---")
p1 = Punto(1, 2)
p2 = Punto(4, 6)
print(f"Distancia entre p1 y p2: {p1.distancia(p2):.2f}")

c1 = CirculoPunto(0, 0, 5)
c2 = CirculoPunto(3, 4, 2)
c1.mostrar()
print(f"Distancia entre centros de c1 y c2: {c1.distancia(c2):.2f}\n")


# ==========================================
# EJERCICIO 6: Circulo, Cilindro y CilindroHueco
# ==========================================
class Circulo:
    def __init__(self, radio=0.0):
        self.Radio = float(radio)

    def LeerRadio(self):
        self.Radio = float(input("Ingrese el radio: "))

    def Circunferencia(self):
        return 2 * math.pi * self.Radio

    def Area(self):
        return math.pi * (self.Radio ** 2)

class Cilindro(Circulo):
    def __init__(self, radio=0.0, altura=0.0):
        super().__init__(radio)
        self.Altura = float(altura)

    def Area(self):
        return (self.Circunferencia() * self.Altura) + (2 * super().Area())

    def Volumen(self):
        return super().Area() * self.Altura

class CilindroHueco(Cilindro):
    def __init__(self, radio_externo=0.0, radio_interno=0.0, altura=0.0):
        super().__init__(radio_externo, altura)
        self.RadioInterno = float(radio_interno)

    def Area(self):
        tapas = 2 * math.pi * (self.Radio ** 2 - self.RadioInterno ** 2)
        lateral_ext = 2 * math.pi * self.Radio * self.Altura
        lateral_int = 2 * math.pi * self.RadioInterno * self.Altura
        return tapas + lateral_ext + lateral_int

    def Volumen(self):
        return math.pi * (self.Radio ** 2 - self.RadioInterno ** 2) * self.Altura

print("--- Ejercicio 6 ---")
circ = Circulo(5)
cil = Cilindro(5, 10)
cil_hueco = CilindroHueco(5, 3, 10)

print(f"Círculo -> Circunferencia: {circ.Circunferencia():.2f} | Área: {circ.Area():.2f}")
print(f"Cilindro -> Área: {cil.Area():.2f} | Volumen: {cil.Volumen():.2f}")
print(f"Cilindro Hueco -> Área: {cil_hueco.Area():.2f} | Volumen: {cil_hueco.Volumen():.2f}")