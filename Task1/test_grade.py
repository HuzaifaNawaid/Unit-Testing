import unittest
from grade import calculate_grade

class GradeTests(unittest.TestCase):
    def test_grade_a(self):
        self.assertEqual(calculate_grade(85), 'A')
    def test_grade_b(self):
        self.assertEqual(calculate_grade(75), 'B')
    def test_grade_c(self):
        self.assertEqual(calculate_grade(65), 'C')
    def test_grade_d(self):
        self.assertEqual(calculate_grade(55), 'D')
    def test_grade_f(self):
        self.assertEqual(calculate_grade(40), 'F')

if __name__ == '__main__':
    unittest.main()
