import random

def slide_row_left(row):
    new_row = row.copy()
    lo, score = 0,0
    for i in range(1,4):
        if new_row[i]==0: continue
        while lo < i:
            if new_row[lo] == 0:
                new_row[lo], new_row[i] = new_row[i], 0
                break
            elif new_row[lo] == new_row[i]:
                new_row[lo], new_row[i] = new_row[lo]+1,0
                score += (1<<(new_row[lo]))
                lo+=1
                break
            lo += 1
    return new_row, score

def transpose(board):
    return [list(r) for r in zip(*board)]

def move(board, direction):
    score = 0
    new_board = [list(r) for r in board]
    if direction == "LEFT":
        for i in range(4):
            new_board[i], score_increase = slide_row_left(new_board[i])
            score += score_increase
    elif direction == "RIGHT":
        for i in range(4):
            new_board[i][::-1], score_increase = slide_row_left(new_board[i][::-1])
            score += score_increase
    elif direction == "DOWN":
        transpose_board = transpose(new_board)
        for i in range(4):
            transpose_board[i][::-1], score_increase = slide_row_left(transpose_board[i][::-1])
            score += score_increase
        new_board = transpose(transpose_board)
    elif direction == "UP":
        transpose_board = transpose(new_board)
        for i in range(4):
            transpose_board[i], score_increase = slide_row_left(transpose_board[i])
            score += score_increase
        new_board = transpose(transpose_board)
    else:
        raise ValueError(f"Not valid direction: {direction}")
    return new_board, score

def legal_moves(board):
    legal = []
    if move(board, "DOWN")[0] != board:
        legal.append("DOWN")
    if move(board, "LEFT")[0] != board:
        legal.append("LEFT")
    if move(board, "RIGHT")[0] != board:
        legal.append("RIGHT")
    if move(board, "UP")[0] != board:
        legal.append("UP")
    return legal

def free_spaces(board):
    positions = [(i,j) for j in range(4) for i in range(4) if board[i][j] == 0]
    return positions

def spawn_tile(board, rng):
    spaces = free_spaces(board)
    change_position = rng.choice(spaces)
    two_or_four = rng.random() # 90% chance of 2, 10% chance of 4
    return change_position, 1 if two_or_four < 0.9 else 2

def game_over(game):
    return not legal_moves(game.board)

class Game:
    def __init__(self, presets = {}, seed = 42):
        self.board = [[0]*4 for i in range(4)]
        self.score = 0
        self.max_tile = 0
        self.moves = 0
        self.rng = random.Random(seed)

        if presets: # manual board setting for testing
            for pair, value in presets.items():
                self.board[pair[0]][pair[1]] = value
        else: # seed generated random start
            start, value = spawn_tile(self.board, self.rng)
            self.board[start[0]][start[1]] = value
            start, value = spawn_tile(self.board, self.rng)
            self.board[start[0]][start[1]] = value

    def __str__(self):
        return "\n".join(" ".join(str(num) for num in row) for row in self.board)

    def next_turn(self, direction):
        if direction not in legal_moves(self.board): raise ValueError(f"Not valid move: {direction}")

        self.board, score_inc = move(self.board, direction)
        self.score += score_inc
        self.moves += 1
        self.max_tile = max(self.max_tile,max(max(row) for row in self.board))

        next_spawn, value = spawn_tile(self.board, self.rng)
        self.board[next_spawn[0]][next_spawn[1]] = value

if __name__ == "__main__":
    g = Game(presets={(1,2): 3, (1,3): 3})
    moves = {"D": "DOWN", "U": "UP", "L": "LEFT", "R": "RIGHT"}
    while True:
        if not legal_moves(g.board):
            print(f"GAME OVER!!! SCORE: {g.score}")
            break
        print(g)
        s = input("Move(U/D/L/R): ")
        while moves[s] not in legal_moves(g.board):
            s = input(f"{s} not valid. Try again: ")

        g.next_turn(moves[s])
        print(g.score)

