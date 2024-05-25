import unittest
from grin.input_reading import *
import contextlib
import io
class TestInputReadingClasses(unittest.TestCase):
    def test_innum_reads_ints(self):
        input = Innum('3')
        self.assertEqual(input.return_value(), 3)
    def test_innum_reads_negative_ints(self):
        input = Innum('-3')
        self.assertEqual(input.return_value(), -3)
    def test_innum_reads_floats(self):
        input = Innum('3.45')
        self.assertEqual(input.return_value(), 3.45)
    def test_innum_reads_negative_floats(self):
        input = Innum('-3.54')
        self.assertEqual(input.return_value(), -3.54)
    def test_innum_gives_error_for_not_int(self):
        input = Innum('Hello')
        with contextlib.redirect_stdout(io.StringIO()) as output:
            result = input.return_value()
        self.assertEqual(output.getvalue(), "Not a number.\n")
    def test_instr_reads_strings(self):
        input = Instr('Boo')
        self.assertEqual(input.return_value(), 'Boo')

if __name__ == '__main__':
    unittest.main()
