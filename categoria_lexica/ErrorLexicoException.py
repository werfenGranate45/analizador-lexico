class ErrorLexicoException(Exception):
    """
    Error que indica si el token procesado no pertence algun clasificador lexico
    """
    def __init__(self, mensaje, linea_archivo = None):
        self.mensaje = mensaje
        self.linea_archivo = linea_archivo

        return super().__init__(mensaje)

    def __str__(self):
        return f"Expresion: {self.mensaje} | Linea error: {self.linea_archivo}."