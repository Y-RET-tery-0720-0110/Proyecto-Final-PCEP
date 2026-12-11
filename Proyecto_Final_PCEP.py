from random import randrange

def display_board(board):
    """Muestra el estado actual del tablero en la consola."""
    print("+-------+-------+-------+")
    for row in range(3):
        print("|       |       |       |")
        print(f"|   {board[row][0]}   |   {board[row][1]}   |   {board[row][2]}   |")
        print("|       |       |       |")
        print("+-------+-------+-------+")

def enter_move(board):
    """Pregunta al usuario su movimiento, valida que sea correcto y actualiza el tablero con 'O'."""
    while True:
        try:
            move = int(input("Ingresa tu movimiento: "))
            if move < 1 or move > 9:
                print("Número fuera de rango. Debe ser un entero entre 1 y 9.")
                continue
            
            # Calcular la fila y columna a partir del número ingresado (1-9)
            row = (move - 1) // 3
            col = (move - 1) % 3
            
            # Verificar si el cuadro está libre (contiene un número entero)
            if isinstance(board[row][col], int):
                board[row][col] = 'O'
                break
            else:
                print("¡Ese cuadro ya está ocupado! Elige otro.")
        except ValueError:
            print("Entrada inválida. Por favor, ingresa un número entero.")

def make_list_of_free_fields(board):
    """Examina el tablero y devuelve una lista con las coordenadas (fila, columna) de los cuadros libres."""
    free = []
    for row in range(3):
        for col in range(3):
            if isinstance(board[row][col], int):
                free.append((row, col))
    return free

def victory_for(board, sign):
    """Verifica si el jugador ('O') o la máquina ('X') ha ganado el juego."""
    # Comprobar filas
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] == sign:
            return True
            
    # Comprobar columnas
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] == sign:
            return True
            
    # Comprobar diagonal principal
    if board[0][0] == board[1][1] == board[2][2] == sign:
        return True
        
    # Comprobar diagonal secundaria
    if board[0][2] == board[1][1] == board[2][0] == sign:
        return True
        
    return False

def draw_move(board):
    """Elige aleatoriamente un cuadro libre y coloca una 'X' (movimiento de la máquina)."""
    free = make_list_of_free_fields(board)
    cnt = len(free)
    if cnt > 0:
        index = randrange(cnt)
        row, col = free[index]
        board[row][col] = 'X'

# --- Inicialización del juego ---
board = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# El primer movimiento de la máquina es siempre colocar una 'X' en el centro
board[1][1] = 'X'

turno_usuario = True

# --- Bucle principal del juego ---
while True:
    display_board(board)
    
    if turno_usuario:
        enter_move(board)
        if victory_for(board, 'O'):
            display_board(board)
            print("¡Has Ganado!")
            break
        turno_usuario = False
    else:
        draw_move(board)
        if victory_for(board, 'X'):
            display_board(board)
            print("¡La máquina ha ganado!")
            break
        turno_usuario = True
        
    # Verificar si hay empate (no quedan casillas libres)
    if len(make_list_of_free_fields(board)) == 0:
        display_board(board)
        print("¡Empate!")
        break