IDENTIFICADOR_ID = 300
NUMERO_BINARIO_ID = 301
NUMERO_OCTAL_ID = 302
NUMERO_HEXADECIMAL_ID = 303
PALABRA_RESERVADA_ID = 304
PALABRAS_ERROR_LEXICO = 305


CARACTERES_ID = {
        ";"  : 59, 
        "="  : 61, 
        "+"  : 43, 
        "-"  : 45, #Menos no es lo mismo que dash
        "/"  : 47, 
        "*"  : 42, 
        ","  : 44, 
        ")"  : 41, 
        "("  : 40 
}
"""
        Diccionario de caractres simples, apunta a su atributo siendo el id de ASCCI
"""

PALABRAS_RESERVADAS = {
        "programa",
        "binario",
        "octal",
        "hexa",
        "leer",
        "escribir",
        "finprograma"
}
"""
Diccionario con su identificador y su clave propia
"""

CARACTERES_ESPECIALES = {
    ";",
    "=",
    "+",
    "-",
    "/",
    "*",
    ",",
    ")",
    "(",
}
"""
Verificacion de caracteres especiales para poder delimitar las expresiones 
en tokens
    """

REGEX_IDENTIFICADOR = r"^[a-z]+$"
REGEX_BINARIO = r"^[01]+B$"
REGEX_OCTAL   = r"^[0-7]+O$"
REGEX_HEXADECIMAL = r"^[0-9A-F]+X$"