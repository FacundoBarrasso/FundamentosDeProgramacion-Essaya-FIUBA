import sixteen

def main():
    tablero = iniciar()
    print("\n"," Sixteen ".center(50,"="),"\n")

    while not sixteen.esta_ordenado(tablero):

        imprimir_tablero(tablero)

        entrada = input("Direcciones: 'w' (arriba), 's' (abajo), 'a' (izquierda), 'd' (derecha). Ingrese el movimiento en formato <fila/columna,direccion> o 'q' para salir: ")
        print()

        if entrada == "q" or entrada == "Q":
            print(f"Has salido del juego\n")
            break
        
        elementos = entrada.split(",")

        if not len(elementos) == 2:
            print(f"\nEntrada no valida\n")
            continue

        if not elementos[0].isdecimal() or len(elementos[0]) != 1:
            print(f"\nEntrada no valida\n")
            continue
        
        fila_o_columna = int(elementos[0])

        if not elementos[1].isalpha() or len(elementos[1]) != 1:
            print(f"\nEntrada no valida\n")
            continue
        
        direccion = elementos[1]
                
        mover(tablero, direccion, fila_o_columna)

    if sixteen.esta_ordenado(tablero):
        imprimir_tablero(tablero)
        print(f"Felicitaciones, ganaste!\n")

def iniciar():
    n_filas = input("Por favor ingrese el alto del tablero (entre 2 y 9): ")
    while not n_filas.isdecimal() or not int(n_filas) in range(2,10):
        n_filas = input("Por favor ingrese el alto del tablero (entre 2 y 9): ")
    
    n_columnas = input("Por favor ingrese el ancho del tablero (entre 2 y 9): ")
    while not n_columnas.isdecimal() or not int(n_columnas) in range(2,10):
        n_columnas = input("Por favor ingrese el ancho del tablero (entre 2 y 9): ")
    
    tablero = sixteen.crear_tablero(int(n_filas), int(n_columnas))
    sixteen.mezclar_tablero(tablero)

    return tablero

def imprimir_tablero(tablero):
    print(f"     ", end="")
    
    for columna in range(len(tablero[0])):
        print(f"{columna}".center(4, " "), end="|")
    print(f"\n     ", end="")
    print("=".center(len(tablero[0])*5,"="))

    for fila in range(len(tablero)):
        print(f"{fila}".ljust(4, " "), end="┃")

        for columna in range(len(tablero[fila])):
            print(f" {tablero[fila][columna]} ".rjust(4, " "), end="|")
        print()
    print()

def mover(tablero, direccion, fila_o_columna):
    if not direccion in ("w", "W", "a", "A", "s", "S", "d", "D"):
        print(f"\nEntrada no valida\n")
    
    if direccion == "w" or direccion == "W":
        if not sixteen.rotar_vertical(tablero, fila_o_columna, "w"):
            print("\nEntrada no valida\n")

    elif direccion == "s" or direccion == "S":
        if not sixteen.rotar_vertical(tablero, fila_o_columna, "s"):
            print("\nEntrada no valida\n")

    elif direccion == "a" or direccion == "A":
        if not sixteen.rotar_horizontal(tablero, fila_o_columna, "a"):
            print("\nEntrada no valida\n")

    elif direccion == "d" or direccion == "D":
        if not sixteen.rotar_horizontal(tablero, fila_o_columna, "d"):
            print("\nEntrada no valida\n")

main()