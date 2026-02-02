# 8-Queens Puzzle Solver with Random Restart Hill Climbing

This is my **first project** exploring AI algorithms. It solves the classic 8-Queens puzzle using a Local Search approach.

## How it Works
The project uses **Hill Climbing** to find a board configuration with zero queen attacks.

* **State Representation**: A 1D list where the index is the Column and the value is the Row.
* **Heuristic**: Counts pairs of queens attacking each other (rows and diagonals).
* **Random Restart**: If the algorithm gets stuck in a local optimum, it triggers a *random_restart()* to begin searching from a new random board.
