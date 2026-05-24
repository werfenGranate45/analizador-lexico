
class LineaArchivo:
    """
    Clase que representa una linea leida por cada archvio en el que se guarda
    """
    def __init__(self, linea_leida: str, numero_linea: int):
        self.linea_leida  = linea_leida
        self.numero_linea = numero_linea
    
    def get_linea_leida(self) -> str:
        return self.linea_leida
    
    def get_numero_linea(self) -> int:
        return self.numero_linea
    
    def get_linea_clave_valor(self) -> dict:
        """
        Retorna los atributos de la clase como un diccionario donde la clave 
        es el numero de linea donde se leyo la linea de codigo
        """
        return {
            self.numero_linea: self.linea_leida
        }
    
    def __str__(self):
        return f"Numero linea: {self.numero_linea} | Linea procesada {self.linea_leida}"
    
        