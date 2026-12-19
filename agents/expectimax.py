from engine import game
from agents.simple_agents import Agent

def new_board_add_tile(board, spawn, tile):
    return_board = [list(r) for r in board]
    game.add_tile(return_board, spawn, tile)
    return return_board

# heuristics

def empty_cells(board):
    return len(game.free_spaces(board))

weights = [[0, 1, 2, 3],
           [7, 6, 5, 4],
           [8, 9, 10, 11],
           [15, 14, 13, 12]
           ]

def weighted(board):
    total = 0
    for i in range(4):
        for a, b in zip(board[i],weights[i]):
            total += (1<<(a+b))
    return total

def combine(board):
    return 0.5*empty_cells(board)+0.5*weighted(board)

class ExpectimaxAgent(Agent):
    def __init__(self, heuristic, depth=2):
        self.heuristic=heuristic
        self.depth=depth
        self.max_cache = {}
        self.chance_cache = {}

    def reset(self):
        self.max_cache={}
        self.chance_cache={}

    def value_max(self, board, depth):
        if depth==0:
            return self.heuristic(board)
        key = (tuple(tuple(r) for r in board), depth)
        if key in self.max_cache:
            return self.max_cache[key]
        legal_moves = game.legal_moves(board)
        if not legal_moves: return 0    # edit later
        max_heuristic = float('-inf')
        for direction in legal_moves:
            new_board = game.move(board, direction)[0]
            
            tile_ev = self.value_chance(new_board, depth)

            max_heuristic = max(max_heuristic,tile_ev)
        self.max_cache[key]=max_heuristic
        return max_heuristic

    def value_chance(self, board, depth):
        key = (tuple(tuple(r) for r in board), depth)
        if key in self.chance_cache:
            return self.chance_cache[key]
        free_spaces = game.free_spaces(board)
        n = len(free_spaces)
        total_heuristic = 0

        for space in free_spaces:
            total_heuristic += self.value_max(new_board_add_tile(board, space, 1), depth-1) * 0.9 / n
            total_heuristic += self.value_max(new_board_add_tile(board, space, 2), depth-1) * 0.1 / n
        self.chance_cache[key]=total_heuristic
        return total_heuristic
        
    def choose_move(self, board):
        legal_moves = game.legal_moves(board)
        if len(legal_moves)==1:
            return legal_moves[0]
        return max(legal_moves, key=lambda direction: self.value_chance(game.move(board, direction)[0], self.depth))
    
