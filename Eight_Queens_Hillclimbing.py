import random

class EightQueens:
    """
    Simple N-Queens solver. Uses local search evaluation.
    State representation: Each Queen has its Column, so we might represent the state
    as a list where index is the Column and value is the Row.
    Example: [0, 4, 7, 5, 2, 6, 1, 3]
    """

    def __init__(self, state=None, n=8):
        if state is None:
            self.state = [random.randint(0, n - 1) for _ in range(n)]
        else:
            self.state = state
        self.n = len(self.state)

    def get_total_conflicts(self, current_state=None):
        """ Calculates the total number of conflicts in a given state. """
        state = current_state if current_state is not None else self.state
        total = 0
        for i in range(len(state)):
            for j in range(i + 1, len(state)):
                # same row check
                if state[i] == state[j]:
                    total += 1
                # diagonal check: distance in rows == distance in columns
                elif abs(state[i] - state[j]) == abs(i - j):
                    total += 1
        return total

    def get_neighbours(self):
        """Generates all possible states caused by moving one queen in its column."""
        neighbours = []
        for col in range(self.n):
            for row in range(self.n):
                if row != self.state[col]:
                    new_state = list(self.state)
                    new_state[col] = row
                    neighbours.append(new_state)
        return neighbours

    def random_restart(self):
        """Resets the board to a new random state."""
        self.state = [random.randint(0, self.n - 1) for _ in range(self.n)]

    def hill_climbing(self):
        """Simple hill climbing implementation, moves to the neighbour with the lowest
        number of conflicts."""
        current_state = self.state
        current_conflicts = self.get_total_conflicts(current_state)

        while True:
            neighbours = self.get_neighbours()
            # finds the best neighbour based on conflict count
            best_neighbour = min(neighbours, key=lambda neighbour: self.get_total_conflicts(neighbour))
            best_conflicts = self.get_total_conflicts(best_neighbour)

            # if no better neighbour is found, it's an optimum
            if best_conflicts >= current_conflicts:
                break

            current_state = best_neighbour
            current_conflicts = best_conflicts
            self.state = current_state

        return current_state, current_conflicts

    def solve(self):
        """Runs the hill climbing algorithm with random restarts until a solution is found."""
        restarts = 0
        while True:
            state, conflicts = self.hill_climbing()
            if conflicts == 0:
                return state, restarts

            self.random_restart()
            restarts += 1

solution, total_restarts = EightQueens().solve()
print(f"Solution {solution} found after {total_restarts} restarts")