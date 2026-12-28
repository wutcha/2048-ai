#pragma once
#include "board.h"

class ExpectimaxAgent { 
    public:
        explicit ExpectimaxAgent(int depth);
        Dir choose_move(Board b);
    private:
        int max_depth;
        double value_max(Board b, int depth);
        double value_chance(Board b, int depth);
};