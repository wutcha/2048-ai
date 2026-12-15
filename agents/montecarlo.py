import engine.game as game
import random
from agents.simple_agents import Agent

def simulate(board, start_dir, agent, rng, cap_moves):
    sim_board, total = game.move(board, start_dir)
    spawn, value = game.spawn_tile(sim_board, rng=rng)
    sim_board[spawn[0]][spawn[1]]=value
    legal_moves = game.legal_moves(sim_board)

    while legal_moves and cap_moves:
        direction = agent.choose_move(sim_board)
        sim_board, points_increase = game.move(sim_board,direction)
        total += points_increase
        spawn, value = game.spawn_tile(sim_board, rng=rng)
        sim_board[spawn[0]][spawn[1]]=value
        legal_moves = game.legal_moves(sim_board)
        cap_moves -= 1
    return total

class MonteCarloAgent(Agent): # super computationally costly? run values to the end
    def __init__(self, seed, k, agent, cap_moves):
        super().__init__(seed=seed)
        self.k = k
        self.agent = agent
        self.cap_moves=cap_moves

    def choose_move(self, board):
        legal_moves = game.legal_moves(board)
        seeds = [(self.rng.randrange(0,2**32)) for i in range(self.k)]
        if len(legal_moves)==1: # saves a little time
            return legal_moves[0]
        else:
            max_points = 0
            best_move = legal_moves[0]

            for move in legal_moves:
                runs = [simulate(board, move, self.agent(seed=seed+1), random.Random(seed), cap_moves=self.cap_moves) for seed in seeds]
                mean = sum(runs)/self.k
                if max_points < mean:
                    max_points = mean
                    best_move = move
            return best_move
