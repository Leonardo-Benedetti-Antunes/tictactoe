"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """

    moves = 0

    for row in board:
        for cell in row:
            if cell != EMPTY:
                moves += 1

    if moves % 2 == 0:
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    possible_moves = set()

    for row_index, row in enumerate(board):
        for cell_index, cell in enumerate(row):
            if cell == EMPTY:
                possible_moves.add((row_index, cell_index))
    
    return possible_moves


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """

    new_board = copy.deepcopy(board)

    row_index, cell_index = action
    if new_board[row_index][cell_index] != EMPTY:
        raise Exception("Invalid move!")
    
    new_board[row_index][cell_index] = player(board)
    
    return new_board


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """

    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != EMPTY:
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != EMPTY:
            return board[0][i]

    if board[0][0] == board[1][1] == board[2][2] != EMPTY:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != EMPTY:
        return board[0][2]

    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    
    if winner(board) != None:
        return True
    
    for row in board:
        for cell in row:
            if cell == EMPTY:
                return False
    
    return True

def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """

    result = winner(board)

    if result == X:
        return 1
    elif result == O:
        return -1
    
    return 0

import math

def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """

    if terminal(board):
        return None

    turn = player(board)

    best_move = None
    if turn == X:
        best_value = -math.inf
        for move in actions(board):
            value = minimax_value(result(board, move), O)
            if value > best_value:
                best_value = value
                best_move = move
    else:
        best_value = math.inf
        for move in actions(board):
            value = minimax_value(result(board, move), X)
            if value < best_value:
                best_value = value
                best_move = move

    return best_move


def minimax_value(board, current_player):
    if terminal(board):
        return utility(board)

    if current_player == X:
        v = -math.inf
        for move in actions(board):
            v = max(v, minimax_value(result(board, move), O))
        return v
    else:
        v = math.inf
        for move in actions(board):
            v = min(v, minimax_value(result(board, move), X))
        return v