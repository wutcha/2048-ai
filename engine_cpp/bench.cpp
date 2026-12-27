#include "board.h"
#include <chrono>
#include <iostream>
#include <random>
#include <vector>

int main() {
    init_tables();
    std::mt19937_64 rng(42);
    std::vector<Board> boards(1000);
    for (Board& b : boards) b = rng();

    const int rounds = 10000;
    Board checksum = 0;
    int score = 0;

    auto start = std::chrono::steady_clock::now();
    for (int i = 0; i < rounds; ++i) {
        for (Board b : boards) {
            for (int d = 0; d < 4; ++d) {
                score = 0;
                checksum ^= move(b, static_cast<Dir>(d), score) + score;
            }
        }
    }
    auto end = std::chrono::steady_clock::now();

    double secs = std::chrono::duration<double>(end - start).count();
    double moves = 4.0*rounds*boards.size();
    std::cout << (moves / secs / 1e6) << ("million moves/sec\n");
}