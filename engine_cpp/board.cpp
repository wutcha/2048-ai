#include "board.h"
#include <iostream>

int get_cell(Board b, int r, int c) {
    return ((b >> (16*r+4*c)) & 0xF);
}

Board set_cell(Board b, int r, int c, int value) {
    int shift = 16*r + 4*c;
    return ((b&~(0xFULL<<(shift)))|Board(value)<<(shift));
}
Row get_row(Board b, int r) {
    return ((b >> (16*r)) & 0xFFFF);
}
Board set_row(Board b, int r, Row values) {
    return ((b&~(0xFFFFULL<<(16*r)))|Board(values)<<(16*r));
}
void print_board(Board b) {
    for (int r = 0; r < 4; ++r) {
        for (int c = 0; c < 4; ++c) {
            std::cout << get_cell(b,r,c) << " ";
        }
        std::cout << "\n";
    }
}