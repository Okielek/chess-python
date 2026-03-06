# --------------------------------------------------------------- BOARD --------------------------------------------------------------------
def setup_chess_board():
    chess_board = [[0 for _ in range(8)] for _ in range(8)]
    # black pieces
    chess_board[0][0] = rook((0,0), "b")
    chess_board[0][7] = rook((0,7), "b")
    
    chess_board[0][1] = knight((0,1), "b")
    chess_board[0][6] = knight((0,6), "b")
    
    chess_board[0][2] = bishop((0,2), "b")
    chess_board[0][5] = bishop((0,5), "b")
    
    chess_board[0][3] = queen((0,3), "b")
    chess_board[0][4] = king((0,4), "b")
    
    for i in range(8):
        chess_board[1][i] = pawn((1,i), "b")
        
    #white pieces
    chess_board[7][0] = rook((7,0), "w")
    chess_board[7][7] = rook((7,7), "w")
    
    chess_board[7][1] = knight((7,1), "w")
    chess_board[7][6] = knight((7,6), "w")
    
    chess_board[7][2] = bishop((7,2), "w")
    chess_board[7][5] = bishop((7,5), "w")
    
    chess_board[7][3] = queen((7,3), "w")
    chess_board[7][4] = king((7,4), "w")
    
    for i in range(8):
        chess_board[6][i] = pawn((6,i), "w")
        
    return chess_board

def print_board(game_state):
    i=8
    for row in game_state.board:
        print(f"{i} " + " ".join(str(cell) if cell!= 0 else ".." for cell in row))
        i-=1
    print("  a^ b^ c^ d^ e^ f^ g^ h^")
    

# --------------------------------------------------------------- LEGAL MOVES --------------------------------------------------------------------

def check_verticals(chess_piece, game_state):
    legal_moves = []
    row, col = chess_piece.current_position

    # rdown
    i = 1
    while(row + i < 8):
        if game_state.board[row + i][col] != 0:
            if game_state.board[row + i][col].colour != chess_piece.colour:
                legal_moves.append((row + i, col))
            break
        else:
            legal_moves.append((row + i, col))
            i+=1
            
    # up
    i = -1
    while(row + i >= 0):
        if game_state.board[row + i][col] != 0:
            if game_state.board[row + i][col].colour != chess_piece.colour:
                legal_moves.append((row + i, col))
            break
        else: 
            legal_moves.append((row + i, col))
            i-=1
    return legal_moves

def check_horizontals(chess_piece, game_state):
    legal_moves = []
    row, col = chess_piece.current_position
    
    # up
    i = 1
    while(col + i < 8):
        if game_state.board[row][col + i] != 0:
            if game_state.board[row][col + i].colour != chess_piece.colour:
                legal_moves.append((row, col + i ))
            break
        else:
            legal_moves.append((row, col + i ))
            i+=1
    # down
    i = -1
    while(col + i >= 0):
        if game_state.board[row][col + i] != 0:
            if game_state.board[row][col + i].colour != chess_piece.colour:
                legal_moves.append((row, col + i ))
            break
        else:
            legal_moves.append((row, col + i ))
            i-=1
            
    return legal_moves

def check_diagonals(chess_piece, game_state):
    legal_moves = []
    row, col = chess_piece.current_position
    deltas = [(1,1), (-1,-1), 
              (1,-1), (-1,1)]
    
    for delta1, delta2 in deltas:
        i, j = delta1, delta2
        while(0<=row + i <=7 and 0 <= col + j <= 7):
            if game_state.board[row + i][col + j] != 0:
                if game_state.board[row + i][col + j].colour != chess_piece.colour:
                    legal_moves.append((row + i, col + j))
                break
            legal_moves.append((row + i, col + j))
            i+=delta1; j+=delta2
            
    return legal_moves

def check_knight_moves(chess_piece, game_state):
    legal_moves = []
    row, col = chess_piece.current_position
    
    deltas = [(-2, -1), (-2,  1),
              (-1, -2), (-1,  2),
              ( 1, -2), ( 1,  2),
              ( 2, -1), ( 2,  1)]
    
    for delta1, delta2 in deltas:
        if (0<=row + delta1<=7 and 0<=col + delta2<=7):
            if game_state.board[row + delta1][col + delta2] == 0:
                legal_moves.append((row + delta1, col + delta2))
            elif game_state.board[row + delta1][col + delta2].colour != chess_piece.colour:
                legal_moves.append((row + delta1, col + delta2))
                
    return legal_moves

def check_king_moves(chess_piece, game_state):
    legal_moves = []
    row, col = chess_piece.current_position
    deltas = [(0,1), (1,0), 
              (1,1), (-1,1),
              (1,-1), (-1,-1), 
              (0,-1), (-1,0)]
    
    for delta1, delta2 in deltas:
        if (0<=row + delta1<=7 and 0<=col + delta2<=7):
            if game_state.board[row + delta1][col + delta2] == 0:
                legal_moves.append((row + delta1, col + delta2))
            elif game_state.board[row + delta1][col + delta2].colour != chess_piece.colour:
                legal_moves.append((row + delta1, col + delta2))
    
    return legal_moves

def check_pawn_moves(chess_piece, game_state):
    legal_moves = []
    row, col = chess_piece.current_position
    colour_table_pawn_moves = {"w":-1, "b":1}
    delta1 = colour_table_pawn_moves[chess_piece.colour]
    
    #forward moves
    if (0<=row + delta1<=7):
        if game_state.board[row + delta1][col] == 0:
            legal_moves.append((row + delta1, col))
    # diagonal attacks
    for delta2 in [-1, 1]:
        if (0<=row + delta1<=7 and 0<=col + delta2<=7):
            if (game_state.board[row + delta1][col + delta2]!=0 and 
                (game_state.board[row + delta1][col + delta2].colour != chess_piece.colour)):
                legal_moves.append((row + delta1, col + delta2))
    
    return legal_moves

def check_special_pawn(chess_piece, game_state):
    special_moves = []
    if (chess_piece.moved is False):
        colour_table_pawn_moves = {"w":-1, "b":1}
        delta1 = colour_table_pawn_moves[chess_piece.colour]
        row, col = chess_piece.current_position
        
        if (0<=row + 2*delta1<=7):
            if game_state.board[row + 2*delta1][col] == 0 and game_state.board[row + delta1][col] == 0:
                special_moves.append((row + 2*delta1, col))
    return special_moves

def check_en_passant(chess_piece, game_state):
    en_passants = []
    colour_table_pawn_moves = {"w":-1, "b":1}
    delta1 = colour_table_pawn_moves[chess_piece.colour]
    row, col = chess_piece.current_position
    
    for delta2 in [-1, 1]:
        if ((row + delta1, col + delta2) in game_state.en_pass):
            en_passants.append((row + delta1, col + delta2))
    
    return en_passants

def check_castle(chess_piece, game_state):
    if chess_piece.moved is True:
        return []
    
    blocked_path = False
    legal_castles =[]
    row, col = chess_piece.current_position
    
    rook1 = game_state.board[row][0]
    rook2 = game_state.board[row][7]
    
    # long castle
    if rook1.moved is False:
        for i in range (1, col):
            if game_state.board[row][i] != 0:
                blocked_path = True
                break
        if not blocked_path:
            legal_castles.append((row, 2))
    
    # short castle
    blocked_path = False            
    if rook2.moved is False:
        for i in range (col + 1, 7):
            if game_state.board[row][i] != 0:
                blocked_path = True
                break
        if not blocked_path:
            legal_castles.append((row, 6))
    
    return legal_castles

# --------------------------------------------------------------- MOVES --------------------------------------------------------------------
        

def move(chess_piece, final_position, game_state):
    row, col = chess_piece.current_position
    f_row, f_col = final_position
    
    if game_state.board[row][col] == 0:
        return 
    
    if final_position not in chess_piece.legal_moves(game_state) and final_position not in chess_piece.special_moves(game_state):
        return 
    
    if type(game_state.board[f_row][f_col]).__name__ == "king":
        if game_state.board[f_row][f_col].colour =="w":
            game_state.w_king_alive = False
        else:
            game_state.b_king_alive = False
    
    game_state.board[f_row][f_col] = chess_piece
    chess_piece.current_position = (f_row, f_col)
    chess_piece.moved = True
    game_state.board[row][col] = 0
    game_state.en_pass = []

def long_castle(king, game_state):
    row, col = king.current_position
    rook = game_state.board[row][0]
    
    game_state.board[row][2] = king
    king.current_position = (row, 2)
    king.moved = True
    
    game_state.board[row][3] = rook
    rook.current_position = (row, 3)
    rook.moved = True
    
    game_state.board[row][col] = 0
    game_state.board[row][0] = 0
    game_state.en_pass = []

def short_castle(king, game_state):
    row, col = king.current_position
    rook = game_state.board[row][7]
    
    game_state.board[row][6] = king
    king.current_position = (row, 6)
    king.moved = True
    
    game_state.board[row][5] = rook
    rook.current_position = (row, 5)
    rook.moved = True
    
    game_state.board[row][7] = 0
    game_state.board[row][col] = 0
    game_state.en_pass = []

def en_passant(pawn, final_position, game_state):
    row, col = pawn.current_position
    f_row, f_col = final_position
    color_table = {"w" : -1, "b": 1}
    delta = color_table[pawn.colour]
    
    game_state.board[f_row][f_col] =  pawn
    pawn.current_position = (f_row, f_col)
    pawn.moved = True
    game_state.board[row][col] = 0
    game_state.board[f_row + delta][ f_col] = 0
    game_state.en_pass = []

# --------------------------------------------------------------- GAME_LOGIC --------------------------------------------------------------------


def next_turn(game_state): # nie dziala en_passant
    while game_state.w_king_alive and game_state.b_king_alive:
        print_board(game_state)
        if game_state.now_moves == "w":
            print("white to move:")
        else:
            print("black to move")
        m = input()
        move_from, move_to = m.split()
        if len(move_from) != 2 or len(move_to) != 2:
            print("wrong format moves should like look like this:")
            print("(piece u want to move) (where you want to move it to)")
            print("f.e: e2 e4")
            continue
        
        if move_from[0] not in "abcdefgh" or move_to[0] not in "abcdefgh" or not move_from[1].isdigit() or not move_to[1].isdigit():
            print("the format of move should look like this:")
            print("e2 e4")
            continue
        
        if  move_from[1] not in "12345678" or move_to[1] not in "12345678":
            print("syntax out of range")
            continue
        
        
        file_to_index = {"a": 0, "b": 1, "c": 2, "d": 3,
                         "e": 4, "f": 5, "g": 6, "h": 7}

        index1_from = 8 -int(move_from[1])
        index2_from = int(file_to_index[move_from[0]])
        starting_position = (index1_from, index2_from)
        
        index1_to = 8 -int(move_to[1])
        index2_to = int(file_to_index[move_to[0]])
        final_position = (index1_to, index2_to)
        
        if game_state.board[index1_from][index2_from] != 0:
            chess_piece = game_state.board[index1_from][index2_from]
        else:
            print("u picked an empty tile")
            continue
        
        if chess_piece.colour != game_state.now_moves:
            print("you are moving not ur piece")
            continue
            
        if final_position in chess_piece.special_moves(game_state):
            class_name = type(chess_piece).__name__
            if class_name == "king":
                if index2_to == 6:
                    short_castle(chess_piece, game_state)
                else:
                    long_castle(chess_piece, game_state)
                
            else:
                if chess_piece.moved:
                    en_passant(chess_piece, final_position, game_state)
                else:
                    move(chess_piece, final_position, game_state)
                    game_state.en_pass.append(final_position)
                
        elif final_position in chess_piece.legal_moves(game_state):
            move(chess_piece, final_position, game_state)
        
        else:
            print("illegal move!")
        
        if game_state.board[index1_from][index2_from] == 0:
            if game_state.now_moves == "w":
                game_state.now_moves = "b"
            else:
                game_state.now_moves = "w"
    if not game_state.b_king_alive:
        print("white wins")
    elif not game_state.w_king_alive:
        print("black wins")
                

def start_game():
    game_state = GameState(setup_chess_board(), [])
    next_turn(game_state)
        

        

    

# --------------------------------------------------------------- CLASSES --------------------------------------------------------------------
class GameState:
    def __init__(self, board, en_pass):
        self.board = board
        self.en_pass = en_pass
        self.now_moves = "w"
        self.w_king_alive = True
        self.b_king_alive = True
    
class chess_piece:
    def __init__(self, current_position, colour):
        self.current_position = current_position
        self.colour = colour
        self.moved = False
    
    def special_moves(self, game_state):
        return []
        
class rook(chess_piece):
    def __str__(self):
        return "r" + self.colour
    
    def legal_moves(self, game_state):
        return check_horizontals(self, game_state) + check_verticals(self, game_state)
        

class bishop(chess_piece):
    def __str__(self):
        return "b" + self.colour
    
    def legal_moves(self, game_state):
        return check_diagonals(self, game_state)

class knight(chess_piece):
    def __str__(self):
        return "k" + self.colour
    
    def legal_moves(self, game_state):
        return check_knight_moves(self, game_state)

class king(chess_piece):
    def __str__(self):
        return "*" + self.colour
    
    def legal_moves(self, game_state):
        return check_king_moves(self, game_state)
    
    def special_moves(self, game_state):
        return check_castle(self, game_state)

class queen(chess_piece):
    def __str__(self):
        return "q" + self.colour
    def legal_moves(self, game_state):
        return check_diagonals(self, game_state) + check_horizontals(self, game_state) + check_verticals(self, game_state)

class pawn(chess_piece):
    def __str__(self):
        return "p" + self.colour
    
    def legal_moves(self, game_state):
        return check_pawn_moves(self, game_state)
    
    def special_moves(self, game_state):
        return check_special_pawn(self, game_state) + check_en_passant(self, game_state)
    

# --------------------------------------------------------------- EXECUTABLES --------------------------------------------------------------------

start_game()