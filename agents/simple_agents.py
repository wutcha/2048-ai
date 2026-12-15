import engine.game as game
import random

class Agent():
    def __init__(self, seed=0):
        self.seed = seed
        self.rng = random.Random(seed)
    def reset(self, seed):
        self.rng = random.Random(seed)

class RandomAgent(Agent):
    def choose_move(self, board):
        return self.rng.choice(game.legal_moves(board))

class GreedyAgent(Agent):
    def choose_move(self, board):
        legal_moves = game.legal_moves(board)
        return max(legal_moves, key = lambda direction: game.move(board, direction)[1])

class CornerAgent(Agent):
    def choose_move(self, board):
        legal_moves = game.legal_moves(board)
        if "DOWN" in legal_moves:
            return "DOWN"
        elif "LEFT" in legal_moves:
            return "LEFT"
        elif "RIGHT" in legal_moves:
            return "RIGHT"
        else:
            return "UP"

class GreedyCornerAgent(Agent):
    def choose_move(self, board):
        legal_moves = game.legal_moves(board)
        max_val = max(legal_moves, key = lambda direction: game.move(board, direction)[1])
        if "DOWN" in legal_moves and game.move(board, "DOWN")[1]==max_val:
            return "DOWN"
        elif "LEFT" in legal_moves and game.move(board, "LEFT")[1]==max_val:
            return "LEFT"
        elif "RIGHT" in legal_moves and game.move(board, "RIGHT")[1]==max_val:
            return "RIGHT"
        else:
            return "UP"

class HumanAgent(Agent):
    moves = {"D": "DOWN", "U": "UP", "L": "LEFT", "R": "RIGHT"}
    def choose_move(self, board):
        s = input("Move(U/D/L/R): ")
        while self.moves[s] not in game.legal_moves(board):
            s = input(f"{s} not valid. Try again: ")
        return self.moves[s]