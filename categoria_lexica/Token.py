class Token:
    """
    Represetancion de un token de nuestro lenguaje
    """
    def __init__(self, lexema, atributo, nombre_identificador, numero_linea = None):
        self.lexema   = lexema
        self.atributo = atributo
        self.clasificacion = nombre_identificador
        self.numero_linea = numero_linea
    
    def __eq__(self, other):
        if not isinstance(other, Token):
            return False

        return self.lexema == other.lexema

    def __hash__(self):
        return hash(self.lexema)

    def __str__(self):
        return f"Lexema: {self.lexema}, Atributo: {self.atributo}, Clasificacion: {self.clasificacion}"