#include "board.h"
#include <cstdio>
#include <cassert>
#include <iostream>

void test_cells() {
    Board b = 0;
    b = set_cell(b, 0, 0, 1);
    b = set_cell(b, 2, 3, 11);
    assert(get_cell(b, 0, 0) == 1);
    assert(get_cell(b, 2, 3) == 11);
    assert(get_cell(b, 1, 1) == 0);

    b = set_cell(b, 0, 0, 5);
    assert(get_cell(b, 0, 0) == 5);
    assert(get_cell(b, 2, 3) == 11);
    
}

void test_rows() {
    Board b = 0;
    b = set_row(b, 1, 0x1234);
    assert(get_row(b, 1) == 0x1234);
    assert(get_row(b, 0) == 0);
    assert(get_cell(b, 1, 3) == 1);
}

void test_init_tables() {
    init_tables();
    Board b = 0;
    b = set_row(b, 0, 0x0000);
    b = set_row(b, 1, 0x0000);
    b = set_row(b, 2, 0x0000);
    b = set_row(b, 3, 0x0211);
    int score = 0;
    b = move(b, UP, score);
    print_board(b);
    //std::cout<<legal_moves(b)<<'\n';

    //assert(score==8);
}

int main() {
    test_cells();
    test_rows();
    test_init_tables();
    std::cout << "All tests passed!\n";
    return 0;
}
