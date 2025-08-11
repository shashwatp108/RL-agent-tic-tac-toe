import numpy as np

def create_board():
    return np.zeros((3, 3), dtype=int)

def check_winner(board):
    for i in range(3):
        if abs(sum(board[i, :])) == 3: return board[i, 0]
        if abs(sum(board[:, i])) == 3: return board[0, i]
    if abs(np.trace(board)) == 3: return board[0, 0]
    if abs(np.trace(np.fliplr(board))) == 3: return board[0, 2]
    return 0

def is_full(board):
    return not np.any(board == 0)

def get_possible_moves(board):
    return list(zip(*np.where(board == 0)))

def get_canonical_state(board):
    """
    Finds the canonical representation of a board state by checking all 8 symmetries.
    """
    symmetries = []
    current_board = board.copy()
    for _ in range(4):
        symmetries.append(tuple(map(tuple, current_board)))
        symmetries.append(tuple(map(tuple, np.fliplr(current_board))))
        current_board = np.rot90(current_board)
    
    return min(symmetries)