import fast2048
from agents.simple_agents import Agent

DIRS = ["LEFT", "RIGHT", "UP", "DOWN"]

def to_int(board):
    return sum(board[r][c] << (4 * (4*r + c)) for r in range(4) for c in range(4))

class CppExpectimaxAgent(Agent):
    def __init__(self, depth, steepness=2.0, mono_power=4.0, w_empty=100, w_mono=1.0, w_merge=100, use_snake=0.0):
        super().__init__(seed=0)
        self.agent = fast2048.ExpectimaxAgent(depth, [steepness, mono_power, w_empty, w_mono, w_merge, use_snake])

    def choose_move(self, board):
        return DIRS[self.agent.choose_move(to_int(board))]