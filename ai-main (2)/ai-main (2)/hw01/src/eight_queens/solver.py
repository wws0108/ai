from typing import List

class NQueensSolver:
    def __init__(self, n: int):
        self.n = n
        self.solutions: List[List[int]] = []

    def solve(self) -> List[List[int]]:
        self.solutions.clear()
        self._backtrack([])
        return self.solutions

    def _backtrack(self, current: List[int]):
        row = len(current)
        if row == self.n:
            self.solutions.append(current[:])
            return
        for col in range(self.n):
            if self._is_safe(current, row, col):
                current.append(col)
                self._backtrack(current)
                current.pop()

    def _is_safe(self, current: List[int], row: int, col: int) -> bool:
        for r, c in enumerate(current):
            if c == col or abs(c - col) == abs(r - row):  # 已修正
                return False
        return True

    def format_solution(self, solution: List[int]) -> List[str]:
        board = []
        for col in solution:
            line = ['.'] * self.n
            line[col] = 'Q'
            board.append(''.join(line))
        return board
