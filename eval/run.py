from engine import game
from agents import simple_agents as simple
from agents.montecarlo import MonteCarloAgent
from agents.expectimax import ExpectimaxAgent, empty_cells, weighted, combine
from agents.cpp_expectimax import CppExpectimaxAgent
import time
from collections import Counter
from multiprocessing import Pool

def show(g):
    lines = []
    for row in g.board:
        lines.append("".join(f"{2**t if t else '.':>7}" for t in row))
        lines.append("")
    lines.append(f"score: {g.score}   move: {g.moves}")
    print("\033[H" + "\033[K\n".join(lines) + "\033[J", end="", flush=True)

def play_one(job, watch=False):
    agent_cls, kwargs, seed = job
    agent = agent_cls(**kwargs)
    g = game.Game(seed=seed)
    move_times = []

    while not game.game_over(g):
        t0 = time.perf_counter()
        next_move = agent.choose_move(g.board)
        g.next_turn(next_move)
        move_times.append(time.perf_counter() - t0)
        if watch:
            show(g)

    return seed, g.score, g.moves, g.max_tile, move_times

def run(agent, kwargs, trials, workers=1):
    jobs = [(agent, kwargs, seed) for seed in range(1000,trials+1000)]
    results = []
    with Pool(workers) as pool:
        for i, res in enumerate(pool.imap_unordered(play_one, jobs), 1):
            results.append(res)
            print(f"{i}/{trials}: seed={res[0]} score={res[1]}, max_tile={2**res[3]}", flush=True)

    results.sort()
    scores = [r[1] for r in results]
    moves = [r[2] for r in results]
    max_values = [r[3] for r in results]
    move_times = [t for r in results for t in r[4]]
    return scores, moves, max_values, move_times

    # scores = []
    # moves = []
    # max_values = []
    # move_times = []
    # for trial in range(trials):
    #     g = game.Game(seed=trial)
    #     t0 = time.perf_counter()
    #     while not game.game_over(g):
    #         t00 = time.perf_counter()
    #         next_move = agent.choose_move(g.board)
    #         g.next_turn(next_move)
    #         move_times.append(time.perf_counter()-t00)
    #         #print(f"move:{next_move} | time per move: {time.perf_counter()-t00:.2f}",flush=True)
    #         #print(g,flush=True)
    #     scores.append(g.score)
    #     moves.append(g.moves)
    #     max_values.append(g.max_tile)
    #     print(f"game {trial+1}/{trials}: score={g.score}, max_tile={2**g.max_tile}, {time.perf_counter() - t0:.1f}s", flush=True)
    #     agent.reset()
    # return scores, moves, max_values, move_times

if __name__ == "__main__":
    current = time.perf_counter()
    agents = ["random", "greedy", "corner", "expectimax"]
    #runs = [run(agent, 100, 2) for agent in [simple.RandomAgent, simple.GreedyAgent, simple.CornerAgent]]
    #print(f"Time: {(time.perf_counter()-current)}")

    runs = []
    # for agent, agentclass in zip(agents, [simple.RandomAgent(0), simple.GreedyAgent(0), simple.CornerAgent(0)]):
    #     current = time.perf_counter()
    #     r = run(agentclass, 1000)
    #     stop = time.perf_counter()
    #     print(f"Time for {agent}: {(stop-current)}")
    #     runs.append(r)

    # special_agents = [ExpectimaxAgent(heuristic=empty_cells,depth=1),
    #                   ExpectimaxAgent(heuristic=empty_cells,depth=2),
    #                   ExpectimaxAgent(heuristic=weighted,depth=1),
    #                   ExpectimaxAgent(heuristic=weighted,depth=2)
    #                   ]

    # for agent in special_agents:
    #     r = run(agent, 100)
    #     runs.append(r)

    #runs.append(run(ExpectimaxAgent(heuristic=weighted,depth=2), 10))
    #runs.append(run(CppExpectimaxAgent(depth=4), 100))

    w_empties = [300]
    #w_merge = [, 300, 1000]

    settings = []

    # for empty in w_empties:
    #     settings.append(empty)
    #     runs.append(run(CppExpectimaxAgent, {"depth": 4, "steepness":2.0, "mono_power": 4, "w_empty": empty, "w_mono": 1, "w_merge": empty, "use_snake": 0.0}, trials=100, workers=24))
    
    play_one((CppExpectimaxAgent,{"depth": 4, "steepness":2.0, "mono_power": 4, "w_empty": 300, "w_mono": 1, "w_merge": 300, "use_snake": 0.0},1135), watch=True)

    for setting, agent in zip(settings, runs):
        #print(agent)
        print(f"w_empty=w_merge: {setting}")
        print(f"Average score: {sum(agent[0])/len(agent[0])} | Median score: {sorted(agent[0])[len(agent[0])//2]} | Max score: {max(agent[0])}")
        print(f"Average moves: {sum(agent[1])/len(agent[1])}")
        print(f"Highest tile: {max(agent[2])}")
        print(f"Average move time: {sum(agent[3])/len(agent[3])}")
        c = Counter(agent[2])
        print(c)
