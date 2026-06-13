# =====================================================================
# Enfoque: Programación Tradicional (Estructurada)
# Descripción: Registro de mascotas usando funciones y diccionarios.
# =====================================================================

def registrar_mascota():
    """Solicita los datos de la mascota por teclado y los devuelve en un diccionario."""
    print("--- Registro de Nueva Mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato): ")
    
    # Validación para asegurar que la edad sea un número válido
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota: "))
            if edad >= 0:
                break
            print("La edad no puede ser negativa.")
        except ValueError:
            print("Por favor, ingrese un número entero válido.")
            
    # Devolvemos los datos agrupados
    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }

def mostrar_informacion(mascota):
    """Muestra la información de la mascota de forma organizada."""
    print("\n==============================")
    print("    INFORMACIÓN DE LA MASCOTA  ")
    print("==============================")
    print(f"Nombre:  {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad:    {mascota['edad']} años")
    print("==============================\n")

def main():
    """Función principal para coordinar la ejecución del programa."""
    mascota_registrada = registrar_mascota()
    mostrar_informacion(mascota_registrada)

if __name__ == "__main__":
    main()