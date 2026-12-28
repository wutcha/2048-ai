#include "expectimax.h"
#include <cmath>
#include <cstdio>
#include <fstream>

int main() {
    init_tables();
    ExpectimaxAgent agent(2);
    std::ifstream in("expected.txt");
    Board b; int depth; double want;
    int total = 0, bad = 0;
    while (in >> b >> depth >> want) {
        double got = agent.value_max(b, depth);
        ++total;
        if (got != want && std::abs(got - want) > 1e-9 * std::abs(want)) {
            if (++bad <= 5) std::printf("depth %d: got %.6f want %.6f\n", depth, got, want);
        }
    }
    std::printf("%d checked, %d wrong\n", total, bad);
}