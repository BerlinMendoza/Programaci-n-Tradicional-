class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print("\nInformación de la mascota")
        print("-" * 30)
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")
        print("-" * 30)

    def hacer_sonido(self):
        sonido = "El animal emitió un sonido"

        if self.especie.lower() == "perro":
            sonido = "¡Guau!"
        elif self.especie.lower() == "gato":
            sonido = "¡Miau!"

        print(f"{self.nombre} dice: {sonido}")