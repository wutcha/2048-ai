from engine import game
from agents import simple_agents as simple
from agents.montecarlo import MonteCarloAgent
from agents.expectimax import ExpectimaxAgent, empty_cells, weighted, combine
from agents.cpp_expectimax import CppExpectimaxAgent
import time
from collections import Counter

def run(agent, trials):
    scores = []
    moves = []
    max_values = []
    move_times = []
    for trial in range(trials):
        g = game.Game(seed=trial)
        t0 = time.perf_counter()
        while not game.game_over(g):
            t00 = time.perf_counter()
            next_move = agent.choose_move(g.board)
            g.next_turn(next_move)
            move_times.append(time.perf_counter()-t00)
            #print(f"move:{next_move} | time per move: {time.perf_counter()-t00:.2f}",flush=True)
            #print(g,flush=True)
        scores.append(g.score)
        moves.append(g.moves)
        max_values.append(g.max_tile)
        print(f"game {trial+1}/{trials}: score={g.score}, max_tile={2**g.max_tile}, {time.perf_counter() - t0:.1f}s", flush=True)
        agent.reset()
    return scores, moves, max_values, move_times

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
    runs.append(run(CppExpectimaxAgent(depth=3), 100))

    for agent in runs:
        #print(f"Agent type number: {name}")
        print(f"Average score: {sum(agent[0])/len(agent[0])} | Median score: {sorted(agent[0])[len(agent[0])//2]} | Max score: {max(agent[0])}")
        print(f"Average moves: {sum(agent[1])/len(agent[1])}")
        print(f"Highest tile: {max(agent[2])}")
        print(f"Average move time: {sum(agent[3])/len(agent[3])}")
        c = Counter(agent[2])
        print(c)
