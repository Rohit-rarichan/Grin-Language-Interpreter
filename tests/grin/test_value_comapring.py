import unittest
from grin.interpreter import GrinInterpreter
from grin.parse_command import parse_command
import contextlib
import io
from grin.run_interpreter import run_interpreter
from grin.value_comparing import value_comparing

class TestGrinInterpreter(unittest.TestCase):
    def test_compare_works_for_two_literals_less(self):
        lines = ["LET A 3", "LET B 5", "GOTO 2 IF A < 4", "PRINT A", "PRINT B", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "5\n")
    def test_compare_works_for_two_literals_less_equal(self):
        lines = ["LET A 3", "LET B 5", "GOTO 2 IF A <= 4", "PRINT A", "PRINT B", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "5\n")
    def test_compare_works_for_two_equal_literals(self):
        lines = ["LET A 3", "LET B 5", "GOTO 2 IF A = 3", "PRINT A", "PRINT B", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "5\n")
    def test_compare_works_for_two_greater_literals(self):
        lines = ["LET A 3", "LET B 5", "GOTO 2 IF A > 2", "PRINT A", "PRINT B", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "5\n")
    def test_compare_works_for_two_literals_greater_equal(self):
        lines = ["LET A 3", "LET B 5", "GOTO 2 IF A >= 2", "PRINT A", "PRINT B", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "5\n")
    def test_compare_works_for_two_not_equal_literals(self):
        lines = ["LET A 3", "LET B 5", "GOTO 2 IF A = 2", "PRINT A", "PRINT B", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "3\n5\n")
    def test_compare_works_for_second_var(self):
        lines = ["LET A 3", "LET B 5", "GOTO 2 IF 2 < A", "PRINT A", "PRINT B", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "5\n")
    def test_compare_works_for_different_types(self):
        lines = ["LET A \"Boo\"", "LET B 5", "GOTO 2 IF 2 < A", "PRINT A", "PRINT B", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "Error in comparison.\n")
    def test_compare_works_for_unintialized_var_2(self):
        lines = ["LET B 5", "GOTO 2 IF 2 < A", "PRINT A", "PRINT B", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "0\n5\n")
    def test_compare_works_for_unintialized_var_1(self):
        lines = ["LET B 5", "GOTO 2 IF A < 2", "PRINT A", "PRINT B", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "5\n")
    def test_compare_works_for_literal_string(self):
        lines = ["LET A 3", "GOSUB \"PRINTABC\" IF A > 2","END", "PRINTABC:  PRINT A", "PRINT B","PRINT C","RETURN", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "3\n0\n0\n")
    def test_runtime_error(self):
        lines = ["IF A > 2","."]
        with contextlib.redirect_stdout(io.StringIO()) as output:
            interpreter = GrinInterpreter(lines)
        self.assertEqual(output.getvalue(), "Error during parsing: Line 1 Column 1: Statement keyword expected\n")

if __name__ == '__main__':
    unittest.main()