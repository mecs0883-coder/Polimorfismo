class FiguraGeometrica:
    def __init__(self, ancho: float, alto: float):
        self.ancho = ancho
        self.alto = alto

    # ------------ ANCHO ------------
    @property
    def ancho(self):
        return self._ancho

    @ancho.setter
    def ancho(self, valor):
        if valor <= 0:
            raise ValueError("El ancho debe ser mayor que 0.")
        self._ancho = valor

    # ------------ ALTO ------------
    @property
    def alto(self):
        return self._alto

    @alto.setter
    def alto(self, valor):
        if valor <= 0:
            raise ValueError("El alto debe ser mayor que 0.")
        self._alto = valor

    # ------------ MÉTODOS ------------
    def area(self):
        return self.ancho * self.alto

    def perimetro(self):
        raise NotImplementedError("Este método debe ser implementado por la subclase.")

    def __str__(self):
        return f"FiguraGeometrica(ancho={self.ancho}, alto={self.alto})"


# ------------------------------------------------------------
#                      CLASE CUADRADO
# ------------------------------------------------------------
class Cuadrado(FiguraGeometrica):
    def __init__(self, lado: float):
        super().__init__(lado, lado)

    @property
    def lado(self):
        return self.ancho

    @lado.setter
    def lado(self, valor):
        self.ancho = valor
        self.alto = valor

    def area(self):
        return self.lado * self.lado

    def perimetro(self):
        return 4 * self.lado

    def __str__(self):
        return f"Cuadrado(lado={self.lado})"


# ------------------------------------------------------------
#                     CLASE RECTÁNGULO
# ------------------------------------------------------------
class Rectangulo(FiguraGeometrica):
    def __init__(self, ancho: float, alto: float):
        super().__init__(ancho, alto)

    def area(self):
        return self.ancho * self.alto

    def perimetro(self):
        return 2 * (self.ancho + self.alto)

    def __str__(self):
        return f"Rectangulo(ancho={self.ancho}, alto={self.alto})"


# ------------------------------------------------------------
#                     FUNCIONES GENERALES
# ------------------------------------------------------------
def sumar_areas(figuras: list):
    total = 0
    for figura in figuras:
        total += figura.area()
    return total


def sumar_perimetros(figuras: list):
    total = 0
    for figura in figuras:
        total += figura.perimetro()
    return total


# ------------------------------------------------------------
#                        PROGRAMA PRINCIPAL
# ------------------------------------------------------------
def main():
    print("=== Creación de Figuras ===")

    # Figuras válidas
    c1 = Cuadrado(4)
    c2 = Cuadrado(7)

    r1 = Rectangulo(2, 5)
    r2 = Rectangulo(10, 3)

    print(c1)
    print(c2)
    print(r1)
    print(r2)

    print("\n=== Áreas y Perímetros ===")
    for fig in [c1, c2, r1, r2]:
        print(f"{fig} → Área: {fig.area()}, Perímetro: {fig.perimetro()}")

    print("\n=== Modificación de valores ===")
    c1.lado = 10
    print("c1 modificado:", c1)

    r1.ancho = 20
    r1.alto = 2
    print("r1 modificado:", r1)

    print("\n=== Probando valores inválidos ===")
    try:
        Cuadrado(-3)
    except ValueError as e:
        print("Error al crear cuadrado:", e)

    try:
        r1.ancho = -10
    except ValueError as e:
        print("Error al modificar rectángulo:", e)

    print("\n=== Suma total ===")
    figuras = [c1, c2, r1, r2]
    print("Suma de áreas:", sumar_areas(figuras))
    print("Suma de perímetros:", sumar_perimetros(figuras))


if __name__ == "__main__":
    main()
