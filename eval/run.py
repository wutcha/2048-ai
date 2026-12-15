from engine import game
from agents import simple_agents as simple
import random, time
from collections import Counter
import matplotlib

def run(agent, trials, agent_seed=0):
    scores = []
    moves = []
    max_values = []
    for trial in range(trials):
        g = game.Game(seed=trial)
        a = agent(agent_seed)

        while not game.game_over(g):
            next_move = a.choose_move(g.board)
            g.next_turn(next_move)

        scores.append(g.score)
        moves.append(g.moves)
        max_values.append(g.max_tile)

    return scores, moves, max_values

if __name__ == "__main__":
    current = time.perf_counter()
    agents = ["random", "greedy", "corner"]
    #runs = [run(agent, 100, 2) for agent in [simple.RandomAgent, simple.GreedyAgent, simple.CornerAgent]]
    #print(f"Time: {(time.perf_counter()-current)}")

    runs = []

    for agent, agentclass in zip(agents, [simple.RandomAgent, simple.GreedyAgent, simple.CornerAgent]):
        current = time.perf_counter()
        r = run(agentclass, 1000, 0)
        stop = time.perf_counter()
        print(f"Time for {agent}: {(stop-current)}")
        runs.append(r)

    for name, agent in zip(agents,runs):
        print(f"Agent type number: {name}")
        print(f"Average score: {sum(agent[0])/len(agent[0])} | Median score: {sorted(agent[0])[50]} | Max score: {max(agent[0])}")
        print(f"Average moves: {sum(agent[1])/len(agent[1])}")
        print(f"Highest tile: {max(agent[2])}")
        c = Counter(agent[2])
        print(c)
