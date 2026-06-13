# =====================================================================
# Enfoque: Programación Orientada a Objetos
# Clase: Mascota (El molde)
# =====================================================================

class Mascota:
    """Clase que representa la plantilla de una Mascota."""
    
    def __init__(self, nombre, especie, edad):
        """Constructor para inicializar los atributos del objeto."""
        self.nombre = nombre      
        self.especie = especie    
        self.edad = edad          

    def mostrar_informacion(self):
        """Muestra los atributos del objeto de forma organizada."""
        print(f"Mascota: [Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años]")

    def hacer_sonido(self):
        """Simula el sonido según la especie de la mascota."""
        especie_clean = self.especie.lower().strip()
        if "perro" in especie_clean:
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif "gato" in especie_clean:
            print(f"{self.nombre} dice: ¡Miau, miau!")
        else:
            print(f"{self.nombre} hace un sonido común.")