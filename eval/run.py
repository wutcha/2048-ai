from engine import game
from agents import simple_agents as simple
from agents.montecarlo import MonteCarloAgent
import time
from collections import Counter

def run(agent, trials):
    scores = []
    moves = []
    max_values = []
    for trial in range(trials):
        g = game.Game(seed=trial)
        t0 = time.perf_counter()
        while not game.game_over(g):
            next_move = agent.choose_move(g.board)
            g.next_turn(next_move)

        scores.append(g.score)
        moves.append(g.moves)
        max_values.append(g.max_tile)
        print(f"game {trial+1}/{trials}: score={g.score}, max_tile={2**g.max_tile}, "
            f"moves={moves}, {time.perf_counter() - t0:.1f}s", flush=True)

    return scores, moves, max_values

if __name__ == "__main__":
    current = time.perf_counter()
    agents = ["random", "greedy", "corner", "montecarlo"]
    #runs = [run(agent, 100, 2) for agent in [simple.RandomAgent, simple.GreedyAgent, simple.CornerAgent]]
    #print(f"Time: {(time.perf_counter()-current)}")

    runs = []

    for agent, agentclass in zip(agents, [simple.RandomAgent(0), simple.GreedyAgent(0), simple.CornerAgent(0)]):
        current = time.perf_counter()
        r = run(agentclass, 50)
        stop = time.perf_counter()
        print(f"Time for {agent}: {(stop-current)}")
        runs.append(r)

    for name, agent in zip(agents,runs):
        print(f"Agent type number: {name}")
        print(f"Average score: {sum(agent[0])/len(agent[0])} | Median score: {sorted(agent[0])[len(agent[0])//2]} | Max score: {max(agent[0])}")
        print(f"Average moves: {sum(agent[1])/len(agent[1])}")
        print(f"Highest tile: {max(agent[2])}")
        c = Counter(agent[2])
        print(c)
