# =====================================================================
# Enfoque: Programación Orientada a Objetos
# Archivo Principal: Creación de objetos de la clase Mascota
# =====================================================================

# Importamos la clase Mascota desde el archivo mascota.py
from mascota import Mascota

def main():
    print("--- Instanciando Objetos en POO ---")
    
    # Creamos dos objetos distintos usando el mismo molde
    mascota1 = Mascota("Luna", "Perro", 3)
    mascota2 = Mascota("Oliver", "Gato", 2)
    
    # Probamos los métodos para la primera mascota
    print("\nEjecutando métodos para mascota1:")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    
    # Probamos los métodos para la segunda mascota
    print("\nEjecutando métodos para mascota2:")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()

if __name__ == "__main__":
    main()