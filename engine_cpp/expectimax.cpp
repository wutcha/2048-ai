#include "expectimax.h"

static double snake(Board b) {
    constexpr Board weights = 0xCDEFBA9845673210

    double total = 0;
    for (int i = 0; i < 4; ++i) {
        for (int j = 0; j < 4; ++j) {
            total += 1<<(get_cell(weights, i, j) + get_cell(b, i, j));
        }
    }
    return total;
}

ExpectimaxAgent::ExpectimaxAgent(int depth) {
    max_depth = depth
}

double::ExpectimaxAgent value_max(Board b, int depth) {
    
}

double::ExpectimaxAgent value_chance(Board b, int depth) {

}

Dir::ExpectimaxAgent choose_move(Board b) {

}

