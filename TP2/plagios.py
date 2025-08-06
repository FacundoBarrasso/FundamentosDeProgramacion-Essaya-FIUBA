import os

FORMATO_A_ANALIZAR = ".txt"

def leer_archivos(directorio: str, n: int):
    """ Funcion que recibe un directorio y un n como tamaño para los ngramas y devuelve un diccionario con los
        archivos del directorio que terminan en la extension necesitada como clave y sus ngramas como valor.
        Si un elemento del directorio proporcionado no es un archivo o no es del formato a analizar,
        lo salta y sigue leyendo el resto"""
    archivos_con_ngramas = {}
    for archivo in os.listdir(directorio):
        if archivo.endswith(FORMATO_A_ANALIZAR):
            ruta = os.path.join(directorio, archivo)
            archivos_con_ngramas[archivo] = procesar_archivo(ruta, n)
    return archivos_con_ngramas


def procesar_archivo(ruta: str, n: int):
    """ Funcion que recibe una ruta de un archivo y un n como tamaño para los ngramas y devuelve un diccionario
        con los ngramas de tamaño n del archivo como clave y su frecuencia de aparicion como valor"""
    try:
        with open(ruta, 'r') as origen:
            ngramas = {}
            ngrama_en_proceso = []

            for linea in origen:
                procesar_linea(linea, n, ngramas, ngrama_en_proceso)
            
            # Agrego el último ngrama que quedo en proceso
            if len(ngrama_en_proceso) == n:
                agregar_ngrama(ngramas, ngrama_en_proceso)
            return ngramas

    except IOError as e:    # IOError funciona como alias de OSError en python 3.3 o superior
        print(f"Error al leer el archivo {ruta}: {e}")


def procesar_linea(linea: str, n: int, ngramas: dict, ngrama_en_proceso: list):
    """ Funcion que recibe una linea de texto, un n como tamaño para los ngramas, un diccionario de ngramas y una lista
        con el ngrama en proceso, actualiza el diccionario de ngramas con los ngramas de la linea procesada y deja
        las palabras sobrantes de la linea en el ngrama en proceso"""
    palabras_linea = limpiar_texto(linea).split()
    for palabra in palabras_linea:
        if len(ngrama_en_proceso) < n:
            ngrama_en_proceso.append(palabra)
        else:
            agregar_ngrama(ngramas, ngrama_en_proceso)
            ngrama_en_proceso.pop(0)
            ngrama_en_proceso.append(palabra)


def agregar_ngrama(ngramas: dict, ngrama_en_proceso: list):
    """ Funcion que recibe un diccionario de ngramas y un ngrama en proceso y lo agrega al diccionario"""
    ngrama_tupla = tuple(ngrama_en_proceso)
    ngramas[ngrama_tupla] = ngramas.get(ngrama_tupla, 0) + 1


def limpiar_texto(texto: str):
    """ Funcion que recibe un texto y devuelve el texto sin ningun caracter especial y en minusculas"""
    texto_sin_especiales = []
    for caracter in texto:
        if caracter.isalnum() or caracter == ' ':
            texto_sin_especiales.append(caracter.lower())
        elif caracter == '\n':
            texto_sin_especiales.append(' ')
    return ''.join(texto_sin_especiales)


def jaccard(archivo1: dict, archivo2: dict):
    """ Funcion que recibe dos diccionarios con los n-gramas de dos archivos y devuelve el porcentaje
        de similaridad con el indice de Jaccard 
        En el caso de que uno de los dos archivos no tenga palabras suficientes para armar ningun ngrama
        devuelve 0 porque la interseccion entre un conjunto y otro conjuno vacio siempre es 0 """
    interseccion = 0
    for ngrama in archivo1:
        if ngrama in archivo2:
            interseccion += archivo1[ngrama] + archivo2[ngrama]
    union = sum(archivo1.values()) + sum(archivo2.values())
    if union == 0:
        return 0
    res = interseccion / union
    return round(res*100, 2)


def calcular_similitud(archivos: dict):
    """ Funcion que recibe el diccionario de archivos que devuelve leer_archivos() y devuelve
        un diccionario con pares de archivos como clave y su similaridad como valor"""
    similaridades = {}
    lista_archivos = list(archivos.keys())

    # Itero los archivos para tener el primero de cada par de archivos a comparar
    for i in range(len(lista_archivos) - 1):
        nombre_archivo_1 = lista_archivos[i]

        # Itero los archivos partir del indice (i + 1) para ir dejando de iterar los que ya fueron comparados en otras iteraciones de i
        for j in range(i + 1, len(lista_archivos)):
            nombre_archivo_2 = lista_archivos[j]
            
            similitud = jaccard(archivos[nombre_archivo_1], archivos[nombre_archivo_2])
            similaridades[(nombre_archivo_1, nombre_archivo_2)] = similitud
    
    return similaridades

