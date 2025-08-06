import plagios
import os


# Descomentar las lineas comentadas para mostrar el tiempo en segundos que tarda en ejecutarse el procesamiento de los archivos
import time


def main():
    
    while True:
        directorio = pedir_directorio()
        if directorio == '':
            break

        n = pedir_entero()
        if n == '':
            break

        inicio = time.time()

        archivos = plagios.leer_archivos(directorio, n)
        similaridades = plagios.calcular_similitud(archivos)

        imprimir(similaridades)

        fin = time.time()
        print(fin-inicio)

        archivo = pedir_archivo()
        guardar_csv(similaridades, archivo)


def pedir_entero():
    while True:
        n = input("Ingrese un numero entre 2 y 9 para dar el tamaño para procesar los n-gramas (o deje vacío para salir): ")
        if n == '':
            print("Saliendo del programa...")
            return ''
        if not n.isdigit() or not 2 <= int(n) < 10:
            print("Número inválido. Intente nuevamente.")
            continue
        return int(n)


def pedir_directorio():
    while True:
        directorio = input("Ingrese el nombre del directorio a escanear (o deje vacío para salir): ")
        if directorio == '':
            print("Saliendo del programa...")
            return ''
        try:
            lista_archivos = os.listdir(directorio)
        except (FileNotFoundError, NotADirectoryError):
            print("El nombre de directorio ingresado no es un directorio o no existe.")
            continue
        if not lista_archivos:
            print("El directorio está vacío.")
            continue
        return directorio


def imprimir(similaridades):
    print("\nResultados sospechosos:")
    i = 0
    for par_de_archivos, similitud in similaridades.items():
        if similitud >= 15:
            i += 1
            print(f"{i}. {par_de_archivos[0]} vs {par_de_archivos[1]} ({similitud}%)")
    print()


def guardar_csv(similaridades, nombre_archivo):
    with open(nombre_archivo, 'w') as destino:
        destino.write("nombre_archivo1,nombre_archivo2,similaridad\n")
        for par_de_archivos, similitud in similaridades.items():
            if similitud >= 1:
                destino.write(f"{par_de_archivos[0]},{par_de_archivos[1]},{similitud}\n")


def pedir_archivo():
    while True:
        nombre_archivo = input("Ingrese el nombre del archivo para guardar el reporte: ")
        if not validar_nombre_archivo(nombre_archivo):
            print("Nombre de archivo inválido. Utilice solo caracteres alfanuméricos, guiones, puntos y espacios.")
            continue
        break
    return nombre_archivo


def validar_nombre_archivo(nombre_archivo):
    caracteres_validos = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_. "
    if nombre_archivo == '':
        return False
    for caracter in nombre_archivo:
        if not caracter in caracteres_validos:
            return False
    return True


main()