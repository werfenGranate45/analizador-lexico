from categoria_lexica.Constantes import CARACTERES_ESPECIALES
from procesamiento_archivo.LineaArchivo import LineaArchivo
from impresion_salida.Tabulacion import Tabulacion

class LecturaLinea:
    def __init__(self, linea_archivo: str, linea_cruda: LineaArchivo  = None):
        """
        Linea de archivo cruda, que se leyo para ser divida y formateada de forma correcta
        generando una lista por cada palabra y simbolo leido
        """
        self.linea_archivo    = linea_archivo
        self.linea_completa   = linea_cruda
        self.tokens_generados = []

    def leer_linea(self):
        """
        Obtenemos los tokens de las lineas leidas
        """
        tokens = []
        palabra = ""
        linea = self.linea_archivo

        for caracter in linea:
            token_hecho = ""
    
            # Si es espacio en blanco
            if caracter.isspace():
                token_hecho = palabra
                palabra = ""
    
                if token_hecho:
                    tokens.append(token_hecho)
    
                continue
            
            # Caracter especial
            if caracter in CARACTERES_ESPECIALES:
                token_hecho = palabra
    
                if palabra:
                    tokens.append(token_hecho)
    
                tokens.append(caracter)
                palabra = ""
    
                continue
            
            palabra += caracter
    
        # AGREGAR EL ÚLTIMO TOKEN
        if palabra:
            tokens.append(palabra)
    
        limpios = [x for x in tokens if x != ""]
        self.tokens_generados.append(limpios)
        
        



        