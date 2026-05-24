from procesamiento_archivo.ManejadorArchivo import ManejadorArchivo
from categoria_lexica.LectorLinea import LecturaLinea
from categoria_lexica.CategoriaLexica import CategoriaLexica
from categoria_lexica.ErrorLexicoException import ErrorLexicoException
from impresion_salida.Tabulacion import Tabulacion

def main():
    try:
        clasificador_lexico = CategoriaLexica()
        tabulacion = Tabulacion() 
        
        programa   = ManejadorArchivo("Ejemplo.txt")
        programa.leer_archivo()
        #Obtenemos las lineas leidas
        lineas_leidas = programa.get_lineas_procesadas() 
    
    #Leemos cada linea leioda del programa
        for linea in lineas_leidas:
        #Obtenemos la linea cruda, como vino en el archivo
            linea_cruda  =  linea.get_linea_leida()
            numero_linea = linea.get_numero_linea()

        #Leemos la linea cruda para encontrar los tokens leidos
            linea_formateada = LecturaLinea(linea_cruda)
            linea_formateada.leer_linea()

        #Generamos una lista de tokens, que leeremos y clasificaremos
            for token in linea_formateada.tokens_generados[0]: 
                clasificador_lexico.clasificacion_lexica(token, numero_linea)
    

        #Identificadores -Simbolos
        tabulacion.tabla_clasificaiones_lexicas(clasificador_lexico.tokens_identificador)
        
        #Tabla de carcteres simples
        tabulacion.tabla_clasificaiones_lexicas(clasificador_lexico.tokens_simples)
        
        #Tabla resevadas
        tabulacion.tabla_palabras_reservadas(clasificador_lexico.tokens_reservadas)
        
        #Binario
        tabulacion.tabla_clasificaiones_lexicas(clasificador_lexico.tokens_binario)
        
        #Octales
        tabulacion.tabla_clasificaiones_lexicas(clasificador_lexico.tokens_octales)
        
        #Hexadecimales
        tabulacion.tabla_clasificaiones_lexicas(clasificador_lexico.tokens_hexales)
        
        #Errores lexico
        tabulacion.tabla_errores_lexicos(clasificador_lexico.tokens_erroneos)
    except ErrorLexicoException as e:
         print(e)

if __name__ == "__main__":
        main()