#include "board.h"
#include <cstdio>
#include <cassert>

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
    b = set_row(b, 0, 0x1111);
    b = set_row(b, 1, 0x0100);
    b = set_row(b, 2, 0x0010);
    b = set_row(b, 3, 0x0211);
    int score = 0;
    b = move(b, LEFT, score);
    print_board(b);
    //assert(score==8);
}

int main() {
    test_cells();
    test_rows();
    test_init_tables();
    std::printf("All tests passed\n");
    return 0;
}
