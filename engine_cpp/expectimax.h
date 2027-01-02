#pragma once
#include "board.h"
#include <unordered_map>
#include <vector>

class ExpectimaxAgent { 
    public:
        explicit ExpectimaxAgent(int depth, std::vector<double> weights);
        Dir choose_move(Board b);
    private:
        int max_depth;
        double value_max(Board b, int depth, double prob);
        double value_chance(Board b, int depth, double prob);
        std::vector<std::unordered_map<Board, double>> chance_cache;
        std::vector<std::unordered_map<Board, double>> max_cache;
};