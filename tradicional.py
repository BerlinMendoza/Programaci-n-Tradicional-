# tradicional.py

def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")

    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }

    return mascota


def mostrar_mascota(mascota):
    print("\nInformación de la mascota")
    print("-" * 30)
    print(f"Nombre: {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad: {mascota['edad']} años")
    print("-" * 30)


mascota = registrar_mascota()
mostrar_mascota(mascota)