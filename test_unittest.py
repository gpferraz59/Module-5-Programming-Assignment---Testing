# Module 5 Testing

import unittest
from app import get_grade

class TestGetGrade(unittest.TestCase):

    def test_score_A(self):
        self.assertEqual(get_grade(95),"A")
    def test_score_F(self):
        self.assertEqual(get_grade(60), "D")
if __name__ == '__main__':
    unittest.main()