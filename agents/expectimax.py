from engine import game

def new_board_add_tile(board, spawn, tile):
    return_board = [list(r) for r in board]
    game.add_tile(return_board, spawn, tile)
    return return_board

# heuristics

def empty_cells(board):
    return len(game.free_spaces(board))

class ExpectimaxAgent:
    def __init__(self, heuristic, depth=2):
        self.heuristic=heuristic
        self.depth=depth
    def value_max(self, board, depth):
        if depth==0:
            return self.heuristic(board)
        
        legal_moves = game.legal_moves(board)
        if not legal_moves: return 0    # edit later
        max_heuristic = float('-inf')
        for direction in legal_moves:
            new_board = game.move(board, direction)[0]
            
            tile_ev = self.value_chance(new_board, depth)

            max_heuristic = max(max_heuristic,tile_ev)

        return max_heuristic

    def value_chance(self, board, depth):
        free_spaces = game.free_spaces(board)
        n = len(free_spaces)
        total_heuristic = 0

        for space in free_spaces:
            total_heuristic += self.value_max(new_board_add_tile(board, space, 1), depth-1) * 0.9 / n
            total_heuristic += self.value_max(new_board_add_tile(board, space, 2), depth-1) * 0.1 / n
                
        return total_heuristic
        
    def choose_move(self, board):
        legal_moves = game.legal_moves(board)
        if len(legal_moves)==1:
            return legal_moves[0]
        return max(legal_moves, key=lambda direction: self.value_chance(game.move(board, direction)[0], self.depth))
    
