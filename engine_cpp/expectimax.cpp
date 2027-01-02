#include "expectimax.h"
#include <algorithm>
#include <bit>
#include <cmath>
#include <limits>
#include <vector>

static double snake_table[4][1<<16];
static int empty_table[1<<16];
static double mono_table[1<<16];
static double combined_row_table[1<<16];
static double combined_col_table[1<<16];

static bool use_snake;

static double w_empty, w_mono, w_merge;

static void init_snake_table(double steepness) {
    constexpr Board weights = 0xCDEFBA9845673210;
    for (int i = 0; i < (1<<16); ++i) {
        Row cur = Row(i);
        for (int r = 0; r < 4; ++r) {
            double total = 0.0;
            for (int c = 0; c < 4; ++c) {
                int tile = ((cur >> (4*c)) & 0xF);
                total += (1<<tile) * std::pow(steepness, get_cell(weights, r, c));
            }
            snake_table[r][i] = total;
        }
    }
}

static void init_empty_table() {
    for (int i = 0; i < (1<<16); ++i) {
        int count = 0;
        for (int c = 0; c < 4; ++c) {
            count += (((i >> (4*c)) & 0xF)==0);
        }
        empty_table[i] = count;
    }
}

static void init_mono_table(double mono_power) {
    for (int i = 0; i < (1<<16); ++i) {
        double down = 0.0;
        double up = 0.0;
        for (int r = 1; r < 4; ++r) {
            double diff = std::pow((i>>(4*r))&0xF, mono_power) - std::pow((i>>(4*r-4))&0xF, mono_power);
            if (diff < 0.0) down -= diff;
            else if (diff > 0.0) up += diff;
        }
        mono_table[i] = std::min(down, up);
    }
}

static double snake(Board b) {
    return snake_table[0][get_row(b,0)] + snake_table[1][get_row(b,1)] + snake_table[2][get_row(b,2)] + snake_table[3][get_row(b,3)];
}

static double empty_cells(Board b) {
    return empty_table[get_row(b,0)] + empty_table[get_row(b,1)] + empty_table[get_row(b,2)] + empty_table[get_row(b,3)];
}

// static double monotonicity(Board b) {
//     Board tb = transpose_board(b);
//     return mono_table[get_row(b,0)] + mono_table[get_row(b,1)] + mono_table[get_row(b,2)] + mono_table[get_row(b,3)] + mono_table[get_row(tb,0)] + mono_table[get_row(tb,1)] + mono_table[get_row(tb,2)] + mono_table[get_row(tb,3)];
// }

// static double merges(Board b) {
//     return empty_cells(move(b, LEFT)) + empty_cells(move(b, UP)) - 2 * empty_cells(b);
// }

static void init_combined_tables() {
    for (int i = 0; i < (1<<16); ++i) {
        int merges = empty_table[(move(Board(i), LEFT))&0xFFFF] - empty_table[i];
        combined_col_table[i] = w_merge * merges - w_mono * mono_table[i];
        combined_row_table[i] = w_empty * empty_table[i] + combined_col_table[i];
    }
}

static double custom_heuristic(Board b) {
    constexpr double B = 1000000;
    Board tb = transpose_board(b);
    return B + combined_row_table[get_row(b,0)] + combined_row_table[get_row(b,1)] + combined_row_table[get_row(b,2)] + combined_row_table[get_row(b,3)] + combined_col_table[get_row(tb,0)] + combined_col_table[get_row(tb,1)] + combined_col_table[get_row(tb,2)] + combined_col_table[get_row(tb,3)];
}

static int distinct_tiles(Board b) {
    int seen = 0;
    for (int i = 0; i < 16; ++i) {
        int tile = (b>>(4*i))&0xF;
        if (tile) seen |= (1<<tile);
    }
    return std::popcount(unsigned(seen));
    
}

ExpectimaxAgent::ExpectimaxAgent(int depth, std::vector<double> weights) {
    max_depth = depth;
    chance_cache.resize(17);
    max_cache.resize(17);
    
    w_empty = weights[2];
    w_mono = weights[3];
    w_merge = weights[4];

    init_snake_table(weights[0]);
    init_empty_table();
    init_mono_table(weights[1]);
    init_combined_tables();

    use_snake = (weights[5]==1);

}

double ExpectimaxAgent::value_max(Board b, int depth, double prob) {
    if (!depth || prob < 0.0001) return use_snake ? snake(b) : custom_heuristic(b);
    auto& cache = max_cache[depth];
    auto it = cache.find(b);
    if (it != cache.end()) return it->second;

    double max_heuristic = 0.0;
    for (int i = 0; i < 4; ++i) {
        Dir d = static_cast<Dir>(i);
        Board new_board = move(b, d);
        if (b != new_board) {
            double tile_ev = ExpectimaxAgent::value_chance(new_board, depth, prob);
            max_heuristic = std::max(max_heuristic, tile_ev);
        }
    }

    cache[b] = max_heuristic;
    return max_heuristic;
}

double ExpectimaxAgent::value_chance(Board b, int depth, double prob) {
    auto& cache = chance_cache[depth];
    auto it = cache.find(b);
    if (it != cache.end()) return it->second;


    double total_heuristic = 0;
    int n = empty_cells(b);
    for (int i = 0; i < 4; ++i) {
        for (int j = 0; j < 4; ++j) {
            if (!get_cell(b, i, j)) {
                total_heuristic += (value_max(set_cell(b, i, j, 1), depth-1, 0.9 * prob / n) * 0.9);
                total_heuristic += (value_max(set_cell(b, i, j, 2), depth-1, 0.1 * prob / n) * 0.1);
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
        double value = value_chance(new_board, std::max(max_depth, distinct_tiles(b)-3), 1.0);
        if (value > max_value) {
            max_value = value;
            ret_direction = d;
        }
    }
    return ret_direction;
}

