from engine.game import move
import random
import time

if __name__=="__main__":
    rng = random.Random(42)
    boards_size = 1000
    boards = [[rng.choices(range(0,16), k=4) for i in range(4)] for _ in range(boards_size)]
    rounds = 100
    directions = ["LEFT", "RIGHT", "UP", "DOWN"]

    start = time.perf_counter()
    for _ in range(rounds):
        for i in range(boards_size):
            for d in directions:
                move(boards[i], d)[0]
    stop = time.perf_counter()

    time = (stop-start)
    moves = 4.0*rounds*boards_size
    print(f"{moves/1e6/time} million moves/sec")

