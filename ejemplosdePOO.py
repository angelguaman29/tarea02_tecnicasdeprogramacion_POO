"""
Este programa demuestra los 4 pilares de la POO:
- Abstracción
- Encapsulamiento
- Herencia
- Polimorfismo
"""
 
# =============================================================================
# CLASE PADRE (ABSTRACCIÓN)
# =============================================================================
# La abstracción permite definir una estructura general sin entrar en detalles
# Esta clase plantilla para todos los electrodomésticos
 
class Electrodomestico:
    """
    Define las características comunes de todos los electrodomésticos.
    """
    
    def __init__(self, marca, consumo):
        
        # ENCAPSULAMIENTO: Atributos privados (__)
        # Los atributos privados solo se pueden acceder mediante métodos
        self.__marca = marca
        self.__consumo = consumo
        self.__encendido = False
    
    # Métodos GET: Para obtener valores de atributos privados
    def get_marca(self):
        """Retorna la marca del electrodoméstico"""
        return self.__marca
    
    def get_consumo(self):
        """Retorna el consumo base en watts"""
        return self.__consumo
    
    def get_encendido(self):
        """Retorna el estado (True=encendido, False=apagado)"""
        return self.__encendido
    
    # Métodos SET: Para modificar atributos privados con validación
    def set_consumo(self, nuevo_consumo):
        """Modifica el consumo base con validación"""
        if nuevo_consumo > 0:
            self.__consumo = nuevo_consumo
        else:
            print("Error: El consumo debe ser positivo")
    
    # Métodos comunes para todos los electrodomésticos
    def encender(self):
        """Enciende el electrodoméstico"""
        self.__encendido = True
        print(f"{self.__marca} encendido")
    
    def apagar(self):
        """Apaga el electrodoméstico"""
        self.__encendido = False
        print(f"{self.__marca} apagado")
    
    # Método que será sobrescrito (POLIMORFISMO)
    def consumo_energia(self):
        """
        Calcula el consumo de energía.
        Este método será implementado de forma diferente en cada subclase.
        """
        return self.__consumo
 
 
# =============================================================================
# SUBCLASE LAVADORA (HERENCIA)
# =============================================================================
# La herencia permite crear clases especializadas basadas en una clase padre
 
class Lavadora(Electrodomestico):
    """
    Clase Lavadora que hereda de Electrodomestico.
   
    """
    
    def __init__(self, marca, consumo, carga_kg):
        """
        Constructor de Lavadora
        
        Parámetros:
            marca: Marca de la lavadora
            consumo: Consumo base en watts
            carga_kg: Capacidad de carga en kilogramos
        """
        # Llamar al constructor de la clase padre
        super().__init__(marca, consumo)
        # Atributo propio de Lavadora
        self.__carga_kg = carga_kg
    
    def get_carga(self):
        """Retorna la capacidad de carga"""
        return self.__carga_kg
    
    # POLIMORFISMO: Método sobrescrito para Lavadora
    def consumo_energia(self):
        """
        Calcula el consumo de energía de la lavadora.
        Fórmula: Consumo base + (carga en kg * 50 watts)
        """
        if self.get_encendido():
            consumo_total = self.get_consumo() + (self.__carga_kg * 50)
            return consumo_total
        else:
            return 0
 
 
# =============================================================================
# SUBCLASE REFRIGERADOR (HERENCIA)
# =============================================================================
 
class Refrigerador(Electrodomestico):
    """
    Clase Refrigerador que hereda de Electrodomestico.
  
    """
    
    def __init__(self, marca, consumo, litros):
        """
        Constructor de Refrigerador
        
        Parámetros:
            marca: Marca del refrigerador
            consumo: Consumo base en watts
            litros: Capacidad en litros
        """
        super().__init__(marca, consumo)
        self.__litros = litros
    
    def get_litros(self):
        """Retorna la capacidad en litros"""
        return self.__litros
    
    # POLIMORFISMO: Método sobrescrito para Refrigerador
    def consumo_energia(self):
        """
        Calcula el consumo de energía del refrigerador.
        Fórmula: Consumo base + (litros * 0.2 watts)
        """
        consumo_total = self.get_consumo() + (self.__litros * 0.2)
        return consumo_total
 
 
# =============================================================================
# SUBCLASE TELEVISOR (HERENCIA)
# =============================================================================
 
class Televisor(Electrodomestico):
    """
    Clase Televisor que hereda de Electrodomestico.
    
    """
    
    def __init__(self, marca, consumo, pulgadas):
        """
        Constructor de Televisor
        
        Parámetros:
            marca: Marca del televisor
            consumo: Consumo base en watts
            pulgadas: Tamaño de pantalla en pulgadas
        """
        super().__init__(marca, consumo)
        self.__pulgadas = pulgadas
    
    def get_pulgadas(self):
        """Retorna el tamaño de pantalla"""
        return self.__pulgadas
    
    # POLIMORFISMO: Método sobrescrito para Televisor
    def consumo_energia(self):
        """
        Calcula el consumo de energía del televisor.
        Fórmula: Consumo base + (pulgadas * 2 watts)
        """
        if self.get_encendido():
            consumo_total = self.get_consumo() + (self.__pulgadas * 2)
            return consumo_total
        else:
            return 0
 
 
# =============================================================================
# PROGRAMA PRINCIPAL
# =============================================================================
 
def main():
    """Función principal que ejecuta el programa"""

    # Crear objetos (instanciar clases)
    
    lavadora = Lavadora("Samsung", 500, 8)
    refrigerador = Refrigerador("LG", 150, 400)
    televisor = Televisor("Sony", 100, 55)
    print("")
    
    # Demostrar ENCAPSULAMIENTO
    print("\n" + "=" * 60)
    print("ENCAPSULAMIENTO")
    print("=" * 60)
    print(f"Marca de lavadora: {lavadora.get_marca()}")
    print(f"Consumo base de TV: {televisor.get_consumo()}W")
    print(f"Capacidad de refrigerador: {refrigerador.get_litros()} litros")
    
    # Demostrar HERENCIA
    print("\n" + "=" * 60)
    print("HERENCIA")
    print("=" * 60)
    print("Todos los electrodomésticos heredan métodos comunes:")
    lavadora.encender()
    televisor.encender()
    refrigerador.encender()
    
    # Demostrar POLIMORFISMO
    print("\n" + "=" * 60)
    print("POLIMORFISMO")
    print("=" * 60)
    print("Mismo método consumo_energia() pero diferente comportamiento:\n")
    
    consumo_lav = lavadora.consumo_energia()
    consumo_ref = refrigerador.consumo_energia()
    consumo_tv = televisor.consumo_energia()
    
    print(f"Lavadora: {consumo_lav}W")
    print(f"  (500W base + 8kg x 50W)")
    
    print(f"\nRefrigerador: {consumo_ref}W")
    print(f"  (150W base + 400L x 0.2W)")
    
    print(f"\nTelevisor: {consumo_tv}W")
    print(f"  (100W base + 55 pulgadas x 2W)")
    
    # Calcular consumo total
    print("\n" + "=" * 60)
    print("CONSUMO TOTAL DEL HOGAR")
    print("=" * 60)
    consumo_total = consumo_lav + consumo_ref + consumo_tv
    print(f"Consumo total: {consumo_total}W")
    print(f"Consumo por hora: {consumo_total / 1000:.2f} kWh")

# Ejecutar el programa
if __name__ == "__main__":
    main()