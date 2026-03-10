import unittest
from src.eight_queens.solver import NQueensSolver

class TestNQueensSolver(unittest.TestCase):
    def test_n4_solution_count(self):
        solver = NQueensSolver(4)
        solutions = solver.solve()
        self.assertEqual(len(solutions), 2)

    def test_n8_solution_count(self):
        solver = NQueensSolver(8)
        solutions = solver.solve()
        self.assertEqual(len(solutions), 92)

    def test_solution_validity(self):
        for n in (4, 8):
            solver = NQueensSolver(n)
            for sol in solver.solve():
                with self.subTest(solution=sol):
                    self.assertTrue(self._is_valid(sol, n))

    def _is_valid(self, queens, n):
        for i in range(n):
            for j in range(i+1, n):
                if queens[i] == queens[j] or abs(queens[i] - queens[j]) == j - i:
                    return False
        return True

if __name__ == '__main__':
    unittest.main()
