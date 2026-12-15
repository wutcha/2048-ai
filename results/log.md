# Super base log
## Simple Agents (Random, Greedy, Corner)
**Date**: 12-14-2026  
**Games Run**: 1000  
**Seed Selection**: 0->1000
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