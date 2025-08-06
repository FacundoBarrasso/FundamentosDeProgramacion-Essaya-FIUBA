"""
Logica del juego Sixteen
"""

import random

rotaciones_al_mezclar = 5000

def crear_tablero(n_filas: int, n_columnas: int) -> list[list[int]]:
    """
    Crea un tablero ordenado, con dimensiones `n_filas` por `n_columnas`.

    El tablero estará representado como una lista de listas de enteros. El
    primer número en la posición `[0][0]` será un 1, el de la izquierda será un
    2, y así sucesivamente hasta completar todos los casilleros, sin repetir
    los números, hasta llegar al número `n_filas * n_columnas`.

    PRECONDICIONES:
        - `n_filas` y `n_columnas` son enteros positivos mayor a uno y menores
        a diez.

    POSTCONDICIONES:
        - la función devuelve un nuevo tablero ordenado de enteros que se puede
        utilizar para llamar al resto de las funciones del módulo.

    EJEMPLO:
        >>> crear_tablero(4, 5)
        [
            [1, 2, 3, 4, 5],
            [6, 7, 8, 9, 10],
            [11, 12, 13, 14, 15],
            [16, 17, 18, 19, 20]
        ]
    """

    tablero = []
    contador = 1
    
    for i in range(n_filas):
        fila = []

        for j in range(n_columnas):
            fila.append(contador)
            contador += 1
        tablero.append(fila)

    return tablero

def rotar_horizontal(tablero: list[list[int]], fila: int, direccion: str) -> bool:
    """
    Rota la fila del tablero, indicada por el índice `fila`, hacia la
    izquierda (`direccion='a'`) o hacia la derecha (`direccion='d'`).

    PRECONDICIONES:
        - `tablero` es una lista de listas de enteros de cualquier dimensión.
        - `fila` es un índice de fila válido en `tablero`.
        - `direccion' debe ser una cadena ("a" o "d") que indica la dirección de rotación.

    POSTCONDICIONES:
        - Si `direccion` es "a" o "d" y `fila` es un índice de fila válido,
          la función realiza la rotación modificando el tablero y devuelve `True`.
        - Caso contrario, no modifica el tablero y devuelve `False`.
    """

    if fila < 0 or fila >= len(tablero):
        return False

    fila_a_rotar = fila_a_rotar = tablero[fila]

    if direccion == "a":
        # Rota a la izquierda
        fila_rotada = fila_a_rotar[1:] + [fila_a_rotar[0]]
    elif direccion == "d":
        # Rota a la derecha
        fila_rotada = [fila_a_rotar[-1]] + fila_a_rotar[:-1]
        
    tablero[fila] = fila_rotada
    return True

    

def rotar_izquierda(tablero: list[list[int]], fila: int) -> bool:
    """
    Rota la fila del tablero, indicada por el índice `fila`, hacia la
    izquierda.

    Por ejemplo, con `fila=1` y `tablero` como a la izquierda, al finalizar
    la función se modificará el tablero para que quede como en la derecha.
    [[1, 2, 3],           [[1, 2, 3],
     [4, 5, 6],    ==>     [5, 6, 4],
     [7, 8, 9]]            [7, 8, 9]]

    PRECONDICIONES:
        - `tablero` es una lista de listas de enteros de cualquier dimensión.

    POSTCONDICIONES:
        - Si `fila` es un índice de filas válido, la función realiza la
        rotación modificando el tablero y devuelve `True`.
        - Caso contrario, no modifica el tablero y devuelve `False`.
    """
    
    return rotar_horizontal(tablero, fila, "a") #Dejo esta funcion solo para no tener que cambiar el sixteen_test original



def rotar_derecha(tablero: list[list[int]], fila: int) -> bool:
    """
    Rota la fila del tablero, indicada por el índice `fila`, hacia la
    derecha.

    Por ejemplo, con `fila=1` y `tablero` como a la izquierda, al finalizar
    la función se modificará el tablero para que quede como en la derecha.
    [[1, 2, 3],           [[1, 2, 3],
     [4, 5, 6],    ==>     [6, 4, 5],
     [7, 8, 9]]            [7, 8, 9]]

    PRECONDICIONES:
        - `tablero` es una lista de lista de enteros de cualquier dimensión.

    POSTCONDICIONES:
        - Si `fila` es un índice de filas válido, la función realiza la
        rotación modificando el tablero y devuelve `True`.
        Caso contrario, no modifica el tablero y devuelve `False`.
    """
    
    return rotar_horizontal(tablero, fila, "d") #Dejo esta funcion solo para no tener que cambiar el sixteen_test original



def rotar_vertical(tablero: list[list[int]], columna: int, direccion: str) -> bool:
    """
    Rota la columna del tablero, indicada por el índice `fila`, hacia
    ariba (`direccion="w"`) o hacia anajo (`direccion="s"`).

    PRECONDICIONES:
        - `tablero` es una lista de listas de enteros de cualquier dimensión.
        - `columna` es un índice de columna válido en `tablero`.
        - `direccion' debe ser una cadena ("w" o "s") que indica la dirección de rotación.

    POSTCONDICIONES:
        - Si `direccion` es "w" o "s" y `columna` es un índice de columna válido,
          la función realiza la rotación modificando el tablero y devuelve `True`.
        - Caso contrario, no modifica el tablero y devuelve `False`.
    """

    if columna < 0 or columna >= len(tablero[0]):
        return False
    
    columna_a_rotar = []

    for fila in range(len(tablero)):
        columna_a_rotar.append(tablero[fila][columna])

    if direccion == "w":
        # Rota hacia arriba
        columna_rotada = columna_a_rotar[1:] + [columna_a_rotar[0]]
    elif direccion == "s":
        # Rota hacia abajo
        columna_rotada = [columna_a_rotar[-1]] + columna_a_rotar[:-1]
        
    for indice, fila in enumerate(tablero):
        fila[columna] = columna_rotada[indice]

    return True
    


def rotar_arriba(tablero: list[list[int]], columna: int) -> bool:
    """
    Rota la columna del tablero, indicada por el índice `columna`, hacia
    arriba.

    Por ejemplo, con `columna=1` y `tablero` como a la izquierda, al finalizar
    la función se modificará el tablero para que quede como en la derecha.
    [[1, 2, 3],           [[1, 5, 3],
     [4, 5, 6],    ==>     [4, 8, 6],
     [7, 8, 9]]            [7, 2, 9]]

    PRECONDICIONES:
        - `tablero` es una lista de lista de enteros de cualquier dimensión.

    POSTCONDICIONES:
        - Si `columna` es un índice de columnas válido, la función realiza la
        rotación modificando el tablero y devuelve `True`.
        Caso contrario, no modifica el tablero y devuelve `False`.
    """
    
    return rotar_vertical(tablero, columna, "w") #Dejo esta funcion solo para no tener que cambiar el sixteen_test original



def rotar_abajo(tablero: list[list[int]], columna: int) -> bool:
    """
    Rota la columna del tablero, indicada por el índice `columna`, hacia
    abajo.

    Por ejemplo, con `columna=1` y `tablero` como a la izquierda, al finalizar
    la función se modificará el tablero para que quede como en la derecha.
    [[1, 2, 3],           [[1, 8, 3],
     [4, 5, 6],    ==>     [4, 2, 6],
     [7, 8, 9]]            [7, 5, 9]]

    PRECONDICIONES:
        - `tablero` es una lista de lista de enteros de cualquier dimensión.

    POSTCONDICIONES:
        - Si `columna` es un índice de columnas válido, la función realiza la
        rotación modificando el tablero y devuelve `True`.
        Caso contrario, no modifica el tablero y devuelve `False`.
    """

    return rotar_vertical(tablero, columna, "s") #Dejo esta funcion solo para no tener que cambiar el sixteen_test original



def esta_ordenado(tablero: list[list[int]]) -> bool:
    """
    Indica si los elementos del tablero se encuentran ordenados de izquierda a
    derecha, arriba a abajo, con el primer elemento siendo un 1 y cada elemento
    subsecuente incrementando su valor por uno.
    Por ejemplo, todo tablero que devuelva `crear_tablero` empieza ordenado.

    PRECONDICIONES:
        - `tablero` es una lista de listas de enteros de cualquier dimensión.
        - Los elementos de `tablero` no tienen números repetidos.
    """

    n_para_chequear = 1

    for fila in range (len(tablero)):
        for columna in range (len(tablero[0])):
            if tablero[fila][columna] != n_para_chequear:
                return False
            
            n_para_chequear += 1

    return True



def mezclar_tablero(tablero: list[list[int]]):
    """
    Realiza ITERACIONES_RANDOM movimientos aleatorios al juego, siendo un
    movimiento cualquiera de las cuatro rotaciones sobre cualquier índice
    respectivo.

    PRECONDICIONES:
        - `tablero` es una lista de listas de enteros de cualquier dimensión.
    """
    
    for n in range(rotaciones_al_mezclar):
        random.choice([rotar_horizontal(tablero, random.randint(0, len(tablero)), "a"), rotar_horizontal(tablero, random.randint(0, len(tablero)), "d"), 
                       rotar_vertical(tablero, random.randint(0, len(tablero[0])), "s"), rotar_vertical(tablero, random.randint(0, len(tablero[0])), "w")])
