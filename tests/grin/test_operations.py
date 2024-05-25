import unittest
from grin.operate import Operate
from grin.operations import *

class TestOperationClass(unittest.TestCase):
    def test_operation_class_returns_correct_left(self):
        operate = Operate(1,2)
        self.assertEqual(operate.left(), 1)
    def test_operation_class_returns_correct_right(self):
        operate = Operate(1,2)
        self.assertEqual(operate.right(), 2)
    def test_operation_class_returns_correct_result(self):
        operate = Operate(1,2)
        self.assertEqual(operate.result(), 0)
class TestAdditionOperation(unittest.TestCase):
    def test_addition_returns_correct_result(self):
        operation = Addition(1,2)
        self.assertEqual(operation.result(), 3)
class TestSubtractionOperation(unittest.TestCase):
    def test_subtraction_returns_correct_result(self):
        operation = Subtraction(2.0,1)
        self.assertEqual(operation.result(), 1.0)
class TestMultiplicationOperation(unittest.TestCase):
    def test_multiplication_returns_correct_result(self):
        operation = Multiplication(3,12.5)
        self.assertEqual(operation.result(), 37.5)
class TestDivisionOperation(unittest.TestCase):
    def test_division_returns_correct_result_for_regular_case(self):
        operation = Division(7,2.0)
        self.assertEqual(operation.result(), 3.5)
    def test_division_returns_correct_result_for_only_ints(self):
        operation = Division(7, 2)
        self.assertEqual(operation.result(), 3)

if __name__ == '__main__':
    unittest.main()