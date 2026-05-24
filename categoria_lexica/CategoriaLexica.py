import re
from categoria_lexica.ErrorLexicoException import ErrorLexicoException
from categoria_lexica.Constantes import *
from categoria_lexica.Token import Token



class CategoriaLexica:
    def __init__(self):
        #Sus clasificaciones lexicas  una tupla por cada identificador p
        self.tokens_reservadas = []
        self.tokens_identificador = set()
        self.tokens_binario = []
        self.tokens_octales = []
        self.tokens_hexales = []
        self.tokens_simples = set()
        self.tokens_erroneos = []
 
    def validar_identificador(self, expresion):
        """Validar identificador, valida si la expresion, entra en categorai de ser un identificador""" 
        return re.fullmatch(REGEX_IDENTIFICADOR, expresion)        
       
    def validar_binario(self, expresion):
        """
        Valida si la expresion es un binario o no lanza una excepcion
        """
        return re.fullmatch(REGEX_BINARIO, expresion)
    
    def validar_hexadecimal(self, expresion):
        """
        Valida si la expresion es un hexadecimal  o lanza una exepcion
        """
        return re.fullmatch(REGEX_HEXADECIMAL, expresion)
        
    def validar_octal(self, expresion):
        """
        Valida si la expreion es un octal  o lanza una expecion
        """
        return re.fullmatch(REGEX_OCTAL, expresion)
        
    def validar_caracteres_simple(self, expresion):
        return expresion in CARACTERES_ESPECIALES
            
    def validar_palabras_reservadas(self, expresion):
        return expresion in PALABRAS_RESERVADAS

    
    def clasificacion_lexica(self, expresion, numero_linea):
        """
        La clasificacion lexica que tendra que ser clasicada de acuerdo
        a los identificadores lexico
        """
        if self.validar_palabras_reservadas(expresion):
            atributo = PALABRA_RESERVADA_ID
            token_reservada = Token(expresion, atributo, "palabra_reservada", numero_linea=numero_linea)
            self.tokens_reservadas.append(token_reservada)
        
        elif self.validar_identificador(expresion):
            token_identificador = Token(expresion, IDENTIFICADOR_ID, "identificadores", numero_linea=numero_linea)
            
            self.tokens_identificador.add(token_identificador)

        elif self.validar_caracteres_simple(expresion):
            atributo_assci = CARACTERES_ID.get(expresion)
            token_simple = Token(expresion, atributo_assci, "Caracter simple", numero_linea=numero_linea)  
            self.tokens_simples.add(token_simple)

        elif self.validar_binario(expresion):
            token_binario = Token(expresion, NUMERO_BINARIO_ID, "Numero binario", numero_linea=numero_linea)
            self.tokens_binario.append(token_binario)
        
        elif self.validar_hexadecimal(expresion):
            token_hexadecimal = Token(expresion, NUMERO_HEXADECIMAL_ID, "Numero Hexadecimal", numero_linea=numero_linea)
            self.tokens_hexales.append(token_hexadecimal)
        
        elif self.validar_octal(expresion):
            token_octal = Token(expresion, NUMERO_OCTAL_ID, "Numero octal", numero_linea=numero_linea)
            self.tokens_octales.append(token_octal)

        else:
           error_lexico = Token(expresion, PALABRAS_ERROR_LEXICO, "error_lexico", numero_linea=numero_linea)
           self.tokens_erroneos.append(error_lexico)

