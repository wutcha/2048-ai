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

int main() {
    test_cells();
    test_rows();
    std::printf("All tests passed\n");
    Board b = 0;
    b = set_row(b, 0, 0x1234);
    b = set_row(b, 1, 0x5678);
    b = set_row(b, 2, 0x9ABC);
    b = set_row(b, 3, 0xD123);
    print_board(b);
    return 0;
}
