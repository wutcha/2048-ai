#pragma once
#include <cstdint>

using Board = uint64_t;
using Row = uint16_t;

/*
column          1       2       3        4
row 1   2^(0)   2^(0-3) 2^(4-7) 2^(8-11) 2^(12-15)
row 2   2^(16)  2^(0-3) 2^(4-7) 2^(8-11) 2^(12-15)
row 3   2^(32)  2^(0-3) 2^(4-7) 2^(8-11) 2^(12-15)
row 4   2^(48)  2^(0-3) 2^(4-7) 2^(8-11) 2^(12-15)
*/

enum Dir {LEFT, RIGHT, UP, DOWN};

struct MoveResult {
    Board board;
    int score;
};

int get_cell(Board b, int r, int c);
Board set_cell(Board b, int r, int c, int value);
Row get_row(Board b, int r);
Board set_row(Board b, int r, Row values);
void print_board(Board b);
Board transpose_board(Board b);
void init_tables();
Board move(Board b, Dir d, int& score);
Board move(Board b, Dir d);
int legal_moves(Board b);