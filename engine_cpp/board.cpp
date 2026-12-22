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

void init_tables() {
    for(int i = 0; i < (1<<16); ++i){
        int score = 0;
        row_left_table[Row(i)] = slide_row_left(Row(i), score);
        score_left_table[Row(i)] = score;
    }
}

Board move(Board b, Dir d, int& score) {
    Board new_b = 0;
    switch d (d == LEFT) {
        for (int r = 0; r < 4; ++r) {
            score += score_left_table[get_row(b, r)];
            new_b = set_row(new_b, r, row_left_table[get_row(b, r)]);
        }
    } else {
        throw std::invalid_argument("Not valid direction");
    }
    return new_b;
}