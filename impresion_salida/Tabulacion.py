from tabulate import tabulate

class Tabulacion:
    def __init__(self):
        pass

    def impresion_simbolos(self):
       pass 

    def tabla_errores_lexicos(self, palabras_errones):
        """
        Imprimir palabras reservadas
        """
        datos = []
        
        for token in palabras_errones:
            datos.append([
                token.lexema,
                token.numero_linea
            ])

        print("TOKENS ERRONEAS")
        
        print(tabulate( 
            datos,
            headers=["Token", "Numero linea"],
            tablefmt="grid"
        ))
    
    def tabla_palabras_reservadas(self, palabras):
        """
        Metodo que es generico y debe tener todos las tablas encontrados
        """
        datos = []

        for token in palabras:
            datos.append([
                token.lexema,
                token.atributo,
                token.clasificacion
            ])

        print("PALABRA RESERVADA")
        print(tabulate(
            datos, 
            headers=["Lexama", "Atributo", "Clasificacion"],
            tablefmt="grid"
        ))

    def tabla_clasificaiones_lexicas(self, palabras):
        """
        Metodo que es generico y debe tener todos las tablas encontrados
        """
        datos = []
        
        for token in palabras:
            datos.append([
                token.lexema,
                token.atributo,
                token.clasificacion
            ])

        print("TOKENS CON SU CLASIFICACION LEXICA")
        print(tabulate(
            datos, 
            headers=["Lexama", "Atributo", "Clasificacion"],
            tablefmt="grid"
        ))



        
