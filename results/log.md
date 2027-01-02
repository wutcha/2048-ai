# Super base log
### Dec 13: Simple agents

1,000 games each

| Agent | Strategy | Mean | Median | Max | Avg moves | %128 | %256 | %512 | %1024 | %2048 | Total time |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Random | Random legal move (seed 0) | 1127 | 1076 | 3184 | 121 | 56.5% | 9.6% | 0% | 0% | 0% | 3.7 s |
| Greedy | Highest immediate score, ties broken by DOWN, LEFT, RIGHT, UP | 3031 | 2808 | 9040 | 256 | 93.8% | 59.6% | 12.8% | 0% | 0% | 11.8 s |
| Corner | First legal move in order DOWN, LEFT, RIGHT, UP | 2524 | 2452 | 7424 | 224 | 90.4% | 50.4% | 4.3% | 0% | 0% | 14.1 s |

### Dec 14: Monte Carlo

50 games

| Agent | Strategy | Mean | Median | Max | Avg moves | %256 | %512 | %1024 | %2048 | Total time |
|---|---|---|---|---|---|---|---|---|---|---|
| MonteCarlo (k=10, cap=50) | Simulate 10 random games per legal move, up to 50 moves each, and pick the best average | 16246 | 15476 | 34796 | 912 | 100% | 96% | 84% | 24% | 958.8 s |

### Dec 18: ExpectimaxAgent
Core Strategy: Follow expectimax algorithm. Simplified, choose move that returns greatest expected value if choosing the "best" future moves.  
| Agent | Settings | Games | Mean | Median | Avg moves | %512 | %1024 | %2048 | %4096 | s/move |
|---|---|---|---|---|---|---|---|---|---|---|
| Random | — | 1000 | 1127 | 1076 | 121 | 0% | 0% | 0% | 0% | 0.000024 |
| Greedy | — | 1000 | 3031 | 2808 | 256 | 12.8% | 0% | 0% | 0% | 0.000031 |
| Corner | — | 1000 | 2524 | 2452 | 224 | 4.3% | 0% | 0% | 0% | 0.000023 |
| MonteCarlo | k=10, cap=50 | 50 | 16246 | 15476 | 912 | 96% | 84% | 24% | 0% | — |
| Expectimax | d=1, empty cells | 100 | 3376 | 3040 | 277 | 21% | 1% | 0% | 0% | 0.000083 |
| Expectimax | d=2, empty cells | 100 | 9022 | 7320 | 577 | 91% | 35% | 0% | 0% | 0.0020 |
| Expectimax | d=1, snake (r=2) | 100 | 3319 | 3060 | 268 | 16% | 1% | 0% | 0% | 0.00010 |
| Expectimax | d=2, snake (r=2) | 100 | 40511 | 36252 | 1970 | 99% | 97% | 81% | 39% | 0.0022 |
| Expectimax | d=3, snake (r=2) | 10 | 82011 | 80448 | 3654 | 100% | 100% | 90% | 70% | 0.0447

### C++ speedup log:
| edit | moves/sec | speedup |
| --- | --- | --- |
| `bench.py` | 0.55 million | - |
| `bench.cpp` | 40.4 million | 73x|
| updated `transpose_board` looping | 49.5 million | 90x |
| bitmasks for `transpose_board` | 102.3 million | **183x** |

testing choose_move  
| program/depth | sec/move | speedup |
| --- | --- | --- |
| python/d=2 | 0.0014 | - |
| cpp(no cache)/d=2 | 0.000035 | 40x |
| python/d=3 | 0.0215 | - |
| cpp(no cache)/d=3 | 0.00091 | 23.6x |
| cpp(cache)/d=2 | 0.00003 | 46.7x |
| cpp(cache)/d=3 | 0.00031 | 69.3x |
| cpp(cache + snake_table precompute)/d=2 | 0.0000138 | 101x |
| cpp(cache + snake_table precompute)/d=3 | 0.000155 | 139x |

### a bunch of expectimax heuristics testing now!

#### baseline
| heuristic | Settings | Games | Mean | Median | Avg moves | %512 | %1024 | %2048 | %4096 | %8192 | %16384 | s/move |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| snake (r=2) | d=3 | 1000 | 78354 | 76616 | 3508 | 100% | 99.6% | 97.7% | 79.3% | 23.3% | 0.2% | 0.00034 |
| snake (r=2) | d=4 | 100 | 95729 | 79936 | 4186 | 100% | 100% | 98% | 88% | 37% | 1% | 0.0047 |

#### various snake steepnesses (snake, d=3, 500 trials each)
| Steepness | Mean | Median | Max | Avg moves | %2048 | %4096 | %8192 | %16384 |
|---|---|---|---|---|---|---|---|---|
| 1.25 | 65940 | 67524 | 168704 | 3026 | 95.2% | 72.0% | 11.4% | 0% |
| 1.5 | 73218 | 71716 | 177544 | 3309 | 98.6% | 77.4% | 18.4% | 0% |
| 1.75 | 71831 | 71640 | 176292 | 3262 | 96.8% | 75.8% | 15.4% | 0% |
| 2.0 | 79471 | 77144 | 244008 | 3553 | 97.0% | 80.2% | 23.2% | 0.4% |
| 2.25 | 78063 | 76652 | 177884 | 3496 | 97.6% | 79.6% | 22.8% | 0% |
| 2.5 | 79631 | 76664 | 177388 | 3561 | 98.0% | 83.2% | 23.4% | 0% |
| 2.75 | 79994 | 76848 | 281512 | 3572 | 97.4% | 81.8% | 23.8% | 0.2% |
| 3.0 | 80130 | 77232 | 177608 | 3583 | 97.4% | 81.2% | 23.0% | 0% |
| 3.25 | 78879 | 76412 | 268792 | 3525 | 97.4% | 80.2% | 23.8% | 0.2% |
| 3.5 | 77521 | 76512 | 176572 | 3485 | 98.6% | 79.0% | 21.6% | 0% |
| 3.75 | 77318 | 76016 | 177164 | 3463 | 95.8% | 78.4% | 23.2% | 0% |
| 4.0 | 77768 | 76740 | 245296 | 3483 | 96.0% | 78.0% | 23.2% | 0.2% |

Between 2.0 - 3.0, steepness is not the limit.  

#### monotonicity (depth 3, 500 games, B=1,000,000, w_empty=100, w_mono=1)

| mono_power | Mean | Median | Max | Avg moves | %2048 | %4096 | %8192 |
|---|---|---|---|---|---|---|---|
| 1.0 | 17534 | 16124 | 36256 | 992 | 25.2% | 0% | 0% |
| 1.5 | 19535 | 16248 | 36528 | 1084 | 34.2% | 0% | 0% |
| 2.0 | 27433 | 27368 | 80260 | 1436 | 62.4% | 7.4% | 0% |
| 2.5 | 43350 | 36800 | 133728 | 2121 | 87.4% | 36.2% | 1.0% |
| 3.0 | 53410 | 56480 | 156872 | 2537 | 93.0% | 55.2% | 2.8% |
| 3.5 | 59815 | 60808 | 162004 | 2793 | 94.2% | 63.4% | 6.6% |
| 4.0 | 61110 | 60972 | 173340 | 2852 | 94.6% | 64.0% | 7.4% |

#### Empties vs. merges grid (depth 3, 500 games, mono_power=4, w_mono=1, B=1,000,000)

| w_empty | w_merge | Mean | Median | Max | Avg moves | %2048 | %4096 | %8192 |
|---|---|---|---|---|---|---|---|---|
| 30 | 100 | 54660 | 51352 | 150040 | 2583 | 92.0% | 54.6% | 5.6% |
| 30 | 300 | 42272 | 36616 | 134564 | 2074 | 82.2% | 34.0% | 1.0% |
| 30 | 1000 | 29591 | 28012 | 123924 | 1518 | 64.8% | 15.0% | 0.2% |
| **100** | **100** | 73812 | 72272 | 176572 | 3343 | 97.6% | 74.0% | 20.4% |
| 100 | 300 | 56565 | 58116 | 135288 | 2650 | 90.6% | 56.2% | 8.4% |
| 100 | 1000 | 31508 | 29564 | 103984 | 1601 | 68.0% | 18.4% | 0.2% |
| 300 | 100 | 66853 | 67748 | 177884 | 3065 | 96.0% | 70.0% | 13.6% |
| **300** | **300** | 76311 | 75176 | 173344 | 3443 | 96.8% | 77.0% | 20.8% |
| 300 | 1000 | 43354 | 36344 | 132988 | 2111 | 85.6% | 35.8% | 1.4% |

Seems best when w_empty = w_merge

#### w_empty = w_merge

| w_empty = w_merge | Mean | Median | %2048 | %4096 | %8192 |
|---|---|---|---|---|---|
| 100 | 73812 | 72272 | 97.6% | 74.0% | 20.4% |
| 200 | 75180 | 72664 | 98.2% | 79.0% | 19.2% |
| 300 | 76311 | 75176 | 96.8% | 77.0% | 20.8% |
| 500 | 67656 | 69632 | 96.6% | 73.8% | 11.4% |
| 1000 | 62006 | 63704 | 96.2% | 66.8% | 6.8% |

#### Big bad depth 4, comparing snake and empty+mono+merge (100 games, seeds 0–99)

mono_power=4, w_mono=1, w_empty=300, w_merge=300, B=1,000,000  

**100 games**  

| Heuristic | Mean | Median | Max | Avg moves | %2048 | %4096 | %8192 | %16384 |
|---|---|---|---|---|---|---|---|---|
| Snake (r=2) | 95729 | 79936 | 262704 | 4186 | 98% | 88% | 37% | 1% |
| Empties + merges + monotonicity | 102763 | 81876 | 253276 | 4479 | 100% | 91% | 42% | 1% |

Combining the heuristic into row and column tables cut time per move by 2.5x
(0.0413 secs to 0.0165 secs, measured with 24 games running in parallel) with
identical scores.

**1k games**

| Heuristic | Mean | Median | Max | Avg moves | %2048 | %4096 | %8192 | %16384 |
|---|---|---|---|---|---|---|---|---|
| Empties + merges + monotonicity | 104070 | 86316 | 337400 | 4515 | 98.1% | 89.1% | 44.9% | 1.5% |
| Snake (r=2) | 87653 | 80148 | 177644 | 3882 | 99.2% | 84.3% | 31.4% | 0% |