# Super base log
### RandomAgent  
Core Strategy: Select randomly between valid moves each turn.  
Seed: 0  
Time: 3.7417 seconds  
Average score: 1126.912  
Median score: 452  
Max score: 3184  
Average moves: 120.64  
| Tile | Count |
|---|---|
| 8 | 96 |
| 7 | 469 |
| 6 | 378 | 
| 5 | 55 | 
| 4 | 2 | 

### GreedyAgent  
Core Strategy: Select move that results in greatest immediate score increase. Tiebreakers broken through order DOWN -> LEFT -> RIGHT -> UP  
Time: 11.8492 seconds  
Average score: 3031.448  
Median score: 1112  
Max score: 9040  
Average moves: 256.379  
| Tile | Count |
|---|---|
| 9 | 128 |
| 8 | 468 |
| 7 | 342 |
| 6 | 60 | 
| 5 | 2 | 

### CornerAgent  
Core Strategy: Always follow first valid move in order of DOWN -> LEFT -> RIGHT -> UP  
Time: 14.0922 seconds  
Average score: 2523.772  
Median score: 916  
Max score: 7424  
Average moves: 223.707  
| Tile | Count |
|---|---|
| 9 | 43 |
| 8 | 461 |
| 7 | 400 |
| 6 | 89 | 
| 5 | 7 | 

### MonteCarloAgent
Core Strategy: At each turn for each legal move, simulate k full games (with a max move depth). Return the move with the highest average score.  
MonteCarlo(k=10, RandomAgent, cap_moves=50), 50 trials  
Time: 958.8407 seconds
Average score: 16246.0  
Median score: 15476  
Max score: 34796  
Average moves: 911.74  
| Tile | Count |
|---|---|
| 11 | 12 |
| 10 | 30 |
| 9 | 6 |
| 8 | 2 |

### ExpectimaxAgent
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

