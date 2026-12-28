import random
import time
from agents.expectimax import ExpectimaxAgent, weighted
from engine.game import legal_moves

def to_int(board):
    return sum(board[r][c] << (4 * (4*r + c)) for r in range(4) for c in range(4))

rng = random.Random(0)
agent = ExpectimaxAgent(weighted, depth=2)

boards = [[[rng.choice([0, 0, 0] + list(range(1, 12))) for _ in range(4)] for _ in range(4)] for i in range(2500)]

with open("engine_cpp/expected.txt", "w") as f:
    times = []
    for board in boards:
        if not legal_moves(board): continue
        start = time.perf_counter()
        dir = agent.choose_move(board)
        stop = time.perf_counter()
        f.write(f"{to_int(board)} {dir}\n")
        times.append(stop-start)
    print(sum(times)/len(times), "avg secs/move")