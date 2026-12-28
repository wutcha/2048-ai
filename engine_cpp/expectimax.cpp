#include "expectimax.h"
#include <algorithm>
#include <limits>
#include <vector>

static double snake_table[4][1<<16];

static void init_snake_table() {
    constexpr Board weights = 0xCDEFBA9845673210;
    for (int i = 0; i < (1<<16); ++i) {
        Row cur = Row(i);
        for (int r = 0; r < 4; ++r) {
            double total = 0.0;
            for (int c = 0; c < 4; ++c) {
                total += (1<<(get_cell(weights, r, c) + ((cur >> (4*c)) & 0xF)));
            }
            snake_table[r][i] = total;
        }
    }
}

static double snake(Board b) {
    return snake_table[0][get_row(b,0)] + snake_table[1][get_row(b,1)] + snake_table[2][get_row(b,2)] + snake_table[3][get_row(b,3)];
}

ExpectimaxAgent::ExpectimaxAgent(int depth) {
    max_depth = depth;
    chance_cache.resize(depth+1);
    max_cache.resize(depth+1);
    init_snake_table();
}

double ExpectimaxAgent::value_max(Board b, int depth) {
    if (!depth) return snake(b);
    auto& cache = max_cache[depth];
    auto it = cache.find(b);
    if (it != cache.end()) return it->second;

    double max_heuristic = 0.0;
    for (int i = 0; i < 4; ++i) {
        Dir d = static_cast<Dir>(i);
        Board new_board = move(b, d);
        if (b != new_board) {
            double tile_ev = ExpectimaxAgent::value_chance(new_board, depth);
            max_heuristic = std::max(max_heuristic, tile_ev);
        }
    }

    cache[b] = max_heuristic;
    return max_heuristic;
}

double ExpectimaxAgent::value_chance(Board b, int depth) {
    auto& cache = chance_cache[depth];
    auto it = cache.find(b);
    if (it != cache.end()) return it->second;


    double total_heuristic = 0;
    int n = 0;
    for (int i = 0; i < 4; ++i) {
        for (int j = 0; j < 4; ++j) {
            if (!get_cell(b, i, j)) {
                total_heuristic += (value_max(set_cell(b, i, j, 1), depth-1) * 0.9);
                total_heuristic += (value_max(set_cell(b, i, j, 2), depth-1) * 0.1);
                n++;
            }
        }
    }
    double result = total_heuristic/n;
    cache[b] = result;
    return total_heuristic/n;
}

Dir ExpectimaxAgent::choose_move(Board b) {
    for (auto& c : max_cache) c.clear();
    for (auto& c : chance_cache) c.clear();

    Dir ret_direction = DOWN;
    double max_value = -std::numeric_limits<double>::infinity();
    for (int i = 0; i < 4; ++i) {
        Dir d = static_cast<Dir>(i);
        Board new_board = move(b,d);
        if (b == new_board) continue;
        double value = value_chance(new_board, max_depth);
        if (value > max_value) {
            max_value = value;
            ret_direction = d;
        }
    }
    return ret_direction;
}

