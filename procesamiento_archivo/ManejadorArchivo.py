from procesamiento_archivo.LineaArchivo import LineaArchivo
import re

class ManejadorArchivo:
    RUTA_EJEMPLOS = r"C:\Users\Luis.Luisss\Documentos\itl-Escuela\AnalizadorLexico\Ejemplos\\"
    """
    Ruta absoluta para poder leer los archvios de ejemplo
    """
    
    def __init__(self, nombre_archivo: str):
        self.nombre_archivo = nombre_archivo
        self.lineas_procesadas: list[LineaArchivo] = [];

    def get_lineas_procesadas(self):
        return self.lineas_procesadas
    
    def get_nombre_archivo(self):
        self.nombre_archivo;

    def dividir_lineas(self, linea_leida: str):
        """
        Metodo que la linean leida la divide en un array cada caracter
        """
        return linea_leida.split(" ")
    

    def leer_archivo(self):
        try:
        
            with open(self.RUTA_EJEMPLOS+self.nombre_archivo, "r", encoding='utf-8') as archivo:
                
                for numero_linea, linea in  enumerate(archivo, start=1):    
                     
                    if not linea.isspace(): 
                        linea_limpia = linea.lstrip()              
                        linea_procesada = LineaArchivo(linea_limpia, numero_linea)
                        
                        self.lineas_procesadas.append(linea_procesada)
                    
        
        except Exception as e:
            raise IOError(f"Error en procesar el archivo: {e.__str__()}")

