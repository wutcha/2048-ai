import random
from agents.expectimax import ExpectimaxAgent, weighted

def to_int(board):
    return sum(board[r][c] << (4 * (4*r + c)) for r in range(4) for c in range(4))

rng = random.Random(0)
agent = ExpectimaxAgent(weighted, depth=2)
with open("engine_cpp/expected.txt", "w") as f:
    for _ in range(200):
        board = [[rng.choice([0, 0, 0] + list(range(1, 12))) for _ in range(4)] for _ in range(4)]
        for depth in (0,1,2):
            f.write(f"{to_int(board)} {depth} {agent.value_max(board, depth)!r}\n")