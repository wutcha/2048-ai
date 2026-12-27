#include "board.h"
#include <iostream>
#include <stdexcept>

static Row row_left_table[1<<16];
static int score_left_table[1<<16];

int get_cell(Board b, int r, int c) {
    return (b >> (16*r+4*c)) & 0xF;
}
static int get_cell(Row r, int i) {
    return (r >> (4*i)) & 0xF;
}
Board set_cell(Board b, int r, int c, int value) {
    int shift = 16*r + 4*c;
    return (b&~(0xFULL<<(shift))) | (Board(value)<<(shift));
}
static Row set_cell(Row r, int i, int value) {
    return (r&~(0xFULL<<(4*i))) | (Row(value)<<(4*i));
}
Row get_row(Board b, int r) {
    return (b >> (16*r)) & 0xFFFF;
}
Board set_row(Board b, int r, Row values) {
    return (b&~(0xFFFFULL<<(16*r))) | (Board(values)<<(16*r));
}
void print_board(Board b) {
    for (int r = 0; r < 4; ++r) {
        for (int c = 0; c < 4; ++c) {
            std::cout << get_cell(b,r,c) << " ";
        }
        std::cout << "\n";
    }
}
static Row slide_row_left(Row r, int& score) {
    int lo = 0;
    for(int i = 1; i < 4; ++i) {
        if (get_cell(r,i)==0) continue;
        while(lo < i) {
            if (get_cell(r,lo)==0) {
                r = set_cell(r, lo, get_cell(r, i));
                r = set_cell(r, i, 0);
                break;
            } else if (get_cell(r,lo) == get_cell(r, i) && get_cell(r,lo) != 15) {
                r = set_cell(r, lo, get_cell(r, lo) + 1);
                r = set_cell(r, i, 0);
                score += (1<<(get_cell(r, lo)));
                ++lo;
                break;
            }
            ++lo;
        }
    }
    return r;
}

static Row reverse_row(Row r) {
    return ((r & 0xF) << 12) | (((r>>4) & 0xF) << 8) | (((r>>8) & 0xF) << 4) | (r>>12); 
}

/*
in hex:
0 shift: 0, 5, 10, 15 -> 0, 5, 10, 15
3 shift: 1, 6, 11 <-> 4, 9, 14
6 shift: 2, 7 <-> 8, 13
9 shift: 3 <-> 12

*/

static Board transpose_board(Board b) {
    constexpr Board no_shift = 0xF0000F0000F0000F;
    constexpr Board left_three = 0x0000F0000F0000F0;
    constexpr Board right_three = 0x0F0000F0000F0000;
    constexpr Board left_six = 0x00000000F0000F00;
    constexpr Board right_six = 0x00F0000F00000000;
    constexpr Board left_nine = 0x000000000000F000;
    constexpr Board right_nine = 0x000F000000000000;

    return (b&no_shift) | ((b&left_three)<<12) | ((b&right_three)>>12) | ((b&left_six)<<24) | ((b&right_six)>>24) | ((b&left_nine)<<36) | ((b&right_nine)>>36);
}

void init_tables() {
    for(int i = 0; i < (1<<16); ++i){
        int score = 0;
        row_left_table[Row(i)] = slide_row_left(Row(i), score);
        score_left_table[Row(i)] = score;
    }
}

Board move(Board b, Dir d, int& score) {
    Board new_b = 0;
    switch (d) {
        case LEFT:
            for (int r = 0; r < 4; ++r) {
                score += score_left_table[get_row(b, r)];
                new_b = set_row(new_b, r, row_left_table[get_row(b, r)]);
            }
            break;
        case RIGHT:
            for (int r = 0; r < 4; ++r) {
                score += score_left_table[reverse_row(get_row(b, r))];
                new_b = set_row(new_b, r, reverse_row(row_left_table[reverse_row(get_row(b, r))]));
            }
            break;
        case UP:
            new_b = transpose_board(b);
            for (int r = 0; r < 4; ++r) {
                score += score_left_table[get_row(new_b, r)];
                new_b = set_row(new_b, r, row_left_table[get_row(new_b, r)]);
            }
            new_b = transpose_board(new_b);
            break;
        case DOWN:
            new_b = transpose_board(b);
            for (int r = 0; r < 4; ++r) {
                score += score_left_table[reverse_row(get_row(new_b, r))];
                new_b = set_row(new_b, r, reverse_row(row_left_table[reverse_row(get_row(new_b, r))]));
            }
            new_b = transpose_board(new_b);
            break;
        default:
            throw std::invalid_argument("Not valid direction");
            break;
    }
    return new_b;
}

Board move(Board b, Dir d) {
    int unused = 0;
    return move(b, d, unused);
}

int legal_moves(Board b) {
    int moves = 0;
    for (int i = 0; i < 4; ++i) {
        Dir d = static_cast<Dir>(i);
        Board new_b = move(b, d);
        if(new_b != b) {
            moves|=(1<<d);
        }
    }
    return moves;
}