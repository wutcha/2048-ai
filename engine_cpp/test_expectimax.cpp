#include "expectimax.h"
#include <cmath>
#include <iostream>
#include <chrono>
#include <fstream>
#include <vector>
#include <string>
#include <stdexcept>

static Dir parse_dir(const std::string& s) {
    if (s == "LEFT")  return LEFT;
    if (s == "RIGHT") return RIGHT;
    if (s == "UP")    return UP;
    if (s == "DOWN")  return DOWN;
    throw std::invalid_argument("bad direction: " + s);
}

int main() {
    init_tables();
    ExpectimaxAgent agent(3);
    std::ifstream in("expected.txt");
    Board b; std::string dir;
    double total_time = 0.0;
    int trials = 0;
    int correct = 0, wrong = 0;
    while (in >> b >> dir) {
        auto start = std::chrono::steady_clock::now();
        Dir d = agent.choose_move(b);
        auto stop = std::chrono::steady_clock::now();
        double secs = std::chrono::duration<double>(stop - start).count();
        total_time += secs;
        if (d != parse_dir(dir)) ++wrong;
        else ++correct;
        ++trials;
    }
    std::cout << "correct: " << (correct) << "| wrong: " << wrong << " | avg time/move: " << (total_time/trials) << '\n'; 
}