import unittest
from grin.interpreter import GrinInterpreter
from grin.parse_command import parse_command
import contextlib
import io
from grin.run_interpreter import run_interpreter
from grin.lexing import GrinLexError
from grin.run_method import run_method
class TestGrinInterpreter(unittest.TestCase):
    def test_empty_list_of_tokens_created(self):
        lines = []
        interpreter = GrinInterpreter(lines)
        self.assertEqual(interpreter.tokens, [])
    def test_create_token_list_works(self):
        lines = ['LET MESSAGE "Hello Boo!"', 'PRINT MESSAGE', '.']
        interpreter = GrinInterpreter(lines)
        self.assertEqual(len(interpreter.tokens), 2)
    def test_error_message_printed_for_parsing_error(self):
        lines = ['fsjadj','.']
        with contextlib.redirect_stdout(io.StringIO()) as output:
            interpreter = GrinInterpreter(lines)
        self.assertEqual(output.getvalue(), 'Error during parsing: Line 1 Column 7: GrinTokenKind.COLON\n')

class TestParseCommand(unittest.TestCase):
    def test_parse_command_works_for_let_int_variables(self):
        lines = ['LET A 3', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        self.assertEqual(interpreter.variables, {'A': 3})
    def test_parse_command_works_for_let_float_variables(self):
        lines = ['LET A 3.45', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        self.assertEqual(interpreter.variables, {'A': 3.45})
    def test_parse_command_works_for_let_string_variables(self):
        lines = ['LET A "Boo"', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        self.assertEqual(interpreter.variables, {'A': 'Boo'})

    def test_parse_command_works_for_print_string_variable(self):
        lines = ['LET A "Boo"','PRINT A', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(output.getvalue(), "Boo\n")
    def test_parse_command_works_for_print_float_variable(self):
        lines = ['LET A 3.45','PRINT A', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(output.getvalue(), "3.45\n")
    def test_adding_value_to_var(self):
        lines = ['LET A 2','ADD A 3', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.variables['A'],5)

    def test_adding_variables_that_have_not_been_initialized(self):
        lines = ['LET A 2','ADD A B', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.variables['A'],2)

    def test_adding_second_variable_that_has_not_been_initialized(self):
        lines = ['LET B 2','ADD A B', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.variables['B'],2)
    def test_adding_float_value_to_var(self):
        lines = ['LET A 2','ADD A 3.45', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.variables['A'],5.45)

    def test_adding_2_variables_changing_1st(self):
        lines = ['LET A 2','LET B 3','ADD A B', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(interpreter.variables['A'],5)
    def test_adding_gives_error_for_incompatable_types(self):
        lines = ['LET A 2','LET B "Boo"','ADD A B', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(output.getvalue(),"Error in operation.\n")
    def test_subtracting_value_from_var(self):
        lines = ['LET A 2','SUB A 1', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.variables['A'],1)

    def test_subtracting_float_value_to_var(self):
        lines = ['LET A 4','SUB A 1.45', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.variables['A'],2.55)

    def test_substract_works_for_2_variables_changing_1st(self):
        lines = ['LET A 3','LET B 2','SUB A B', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(interpreter.variables['A'],1)
    def test_substract_works_for_2_variables_leaving_2nd_unchanged(self):
        lines = ['LET A 3','LET B 2','SUB A B', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(interpreter.variables['B'],2)
    def test_subtracting_gives_error_for_incompatable_types(self):
        lines = ['LET A 2','LET B "Boo"','SUB A B', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(output.getvalue(),"Error in operation.\n")

    def test_multiplying_value_to_var(self):
        lines = ['LET A 2','MULT A 3', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.variables['A'],6)

    def test_multiplying_float_value_to_var(self):
        lines = ['LET A 4','MULT A 1.5', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.variables['A'],6.0)

    def test_multiplying_works_for_2_variables_changing_1st(self):
        lines = ['LET A 3','LET B 2','MULT A B', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(interpreter.variables['A'],6)
    def test_multiplying_works_for_2_variables_leaving_2nd_unchanged(self):
        lines = ['LET A 3','LET B 2','MULT A B', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(interpreter.variables['B'],2)
    def test_dividing_value_from_var(self):
        lines = ['LET A 2','DIV A 2', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.variables['A'],1)

    def test_dividing_float_value_from_var(self):
        lines = ['LET A 6','DIV A 1.5', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.variables['A'],4.0)

    def test_dividing_works_for_2_variables_changing_1st(self):
        lines = ['LET A 6','LET B 2','DIV A B', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(interpreter.variables['A'],3.0)
    def test_dividing_works_for_2_variables_leaving_2nd_unchanged(self):
        lines = ['LET A 6','LET B 2','DIV A B', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(interpreter.variables['B'],2)
    def test_dividing_gives_error_for_incompatable_types(self):
        lines = ['LET A 2','LET B "Boo"','DIV A B', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(output.getvalue(),"Error in operation.\n")
    def test_goto_goes_to_correct_line_number_forward(self):
        lines = ['LET A 2', 'GOTO 2','LET B "Boo"', 'DIV A 2','.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.get_current_line(),3)
    def test_goto_goes_to_correct_line_number_backward(self):
        lines = ['LET A 2', 'LET B "Boo"','LET C "Boo"', 'GOTO -2','DIV A 2','.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        parse_command(interpreter.get_tokens()[2], interpreter)
        parse_command(interpreter.get_tokens()[3], interpreter)
        self.assertEqual(interpreter.get_current_line(),1)

    def test_goto_gives_error_for_0_line_number(self):
        lines = ['LET A 2', 'LET B "Boo"', 'GOTO 0','DIV A 2','.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(output.getvalue(),"Invalid line number.\n")
    def test_goto_gives_error_for_larger_line_number(self):
        lines = ['LET A 2', 'LET B "Boo"', 'GOTO 5','DIV A 2','.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(output.getvalue(),"Invalid line number.\n")

    def test_goto_goes_to_correct_var_forward(self):
        lines = ['LET A 2', 'GOTO A','LET B "Boo"', 'DIV A 2','.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.get_current_line(),3)

    def test_goto_goes_to_correct_var_back(self):
        lines = ['LET A 2','LET C -1','LET B "Boo"', 'GOTO C','DIV A 2','.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        parse_command(interpreter.get_tokens()[2], interpreter)
        parse_command(interpreter.get_tokens()[3], interpreter)
        self.assertEqual(interpreter.get_current_line(),2)
    def test_goto_goes_to_correct_label_back(self):
        lines = ['LET A 2', 'ZC: PRINT Z','GOTO "ZC"','LET B "Boo"', 'DIV A 2','.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.get_current_line(),1)
    def test_goto_goes_to_correct_label_back(self):
        lines = ['LET A 2', 'GOTO "ZC"','LET B "Boo"', 'DIV A 2','ZC: PRINT Z','.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(interpreter.get_current_line(),4)
    def test_goto_gives_error_for_label_if_not_correct_type(self):
        lines = ['LET A 2','LET B 2.0','GOTO B', 'DIV A 2','Boo: PRINT A','.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(output.getvalue(),"Invalid GOTO command.\n")
    def test_goto_gives_error_for_non_existent_var(self):
        lines = ['LET A 2','LET B 2.0','GOTO C', 'DIV A 2','Boo: PRINT A','.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(output.getvalue(),"Invalid GOTO command.\n")

    def test_goto_gives_error_for_non_existent_label(self):
        lines = ['LET A 2', 'LET B 2.0', 'GOTO \"CZ\"', 'DIV A 2', 'Boo: PRINT A', '.']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        parse_command(interpreter.get_tokens()[1], interpreter)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            parse_command(interpreter.get_tokens()[2], interpreter)
        self.assertEqual(output.getvalue(), "Invalid GOTO command.\n")
    def test_is_running_returns_true(self):
        lines = ['LET A 2','LET B 2']
        interpreter = GrinInterpreter(lines)
        self.assertEqual(interpreter.is_running(), True)

    def test_print_works_for_variable_not_assigned_alredy(self):
        lines = ['LET A 2','PRINT B']
        interpreter = GrinInterpreter(lines)
        parse_command(interpreter.get_tokens()[0], interpreter)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            parse_command(interpreter.get_tokens()[1], interpreter)
        self.assertEqual(output.getvalue(), "0\n")

    def test_print_works_for_literal(self):
        lines = ['PRINT 5']
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            parse_command(interpreter.get_tokens()[0], interpreter)
        self.assertEqual(output.getvalue(), "5\n")

    def test_go_sub_works_for_variable(self):
        lines = ["LET A 1", "GOSUB 4", "PRINT A", "PRINT B", "END", "LET A 2", "LET B 3","RETURN", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "2\n3\n")
    def test_sub_method_doesnt_work(self):
        lines = ["LET A 1","END","GOSUB 4","."]
        with contextlib.redirect_stdout(io.StringIO()) as output:
            interpreter = GrinInterpreter(lines)
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "")

class TestFullPrograms(unittest.TestCase):
    def test_works_for_labeled_line(self):
        lines = ["LET A 1", "BC: PRINT A", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "1\n")

    def test_works_for_operations_on_strings(self):
        lines = ["LET A \"Boo\"", "ADD A \"BooBoo\"", "PRINT A","."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "BooBooBoo\n")
    def test_works_for_gosub_with_true_conditional(self):
        lines = ["LET A 3", "GOSUB A IF A = 3", "LET A 2", "END","PRINT A", "RETURN","."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "3\n")
    def test_works_for_gosub_with_false_conditional(self):
        lines = ["LET A 3", "GOSUB A IF A < 3", "PRINT A", "END","PRINT A", "RETURN","."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "3\n")
    def test_works_for_gosub_with_false_conditional(self):
        lines = ["LET A 3", "GOSUB A IF A < 3", "PRINT A", "END","PRINT A", "RETURN","."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(interpreter.is_running(), False)

    def test_multiplying_sting_by_neg_number_doesnt_work(self):
        lines = ["LET A \"Boo\"", "MULT A -3","."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "Error in operation.\n")
    def test_multiplying_neg_by_string_number_doesnt_work(self):
        lines = ["LET A \"Boo\"","LET B -3", "MULT B A","."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "Error in operation.\n")
    def test_invalid_input_raises_lex_error(self):
        lines = ["LET A #","."]
        with contextlib.redirect_stdout(io.StringIO()) as output:
            interpreter = GrinInterpreter(lines)
        self.assertEqual(output.getvalue(), "Error during lexing: Line 1 Column 7: Invalid character\n")
    def test_no_gosub_found_works(self):
        lines = ["GOSUB 2 IF A > 2","LET A 4", "PRINT A","RETURN","."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "4\nNo GOSUB FOUND.\n")
    def test_gosub_found_works(self):
        lines = ["GOSUB 2 IF A > 2","LET A 4", "PRINT A","RETURN","."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "4\nNo GOSUB FOUND.\n")
    def test_vars_can_be_added_for_let(self):
        lines = ["LET A 1", "LET B A", "PRINT B", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "1\n")
    def test_vars_can_be_added_for_let_if_both_nonexistent(self):
        lines = ["LET B A", "PRINT B","PRINT A", "."]
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(), "0\n0\n")
    def test_goto_goes_to_correct_label_with_var_before(self):
        lines = ['LET A 2','Boo: PRINT A', "END",'LET B "Boo"','GOTO B', 'DIV A 2','.']
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(),"2\n")
    def test_goto_goes_to_correct_label_with_var(self):
        lines = ['LET A 2','LET B "Boo"','GOTO B', 'DIV A 2','Boo: PRINT A','.']
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(),"2\n")
    def test_multiplying_gives_error_for_incompatable_types(self):
        lines = ['LET A 2','LET B "Boo"','MULT A B',"PRINT A", '.']
        interpreter = GrinInterpreter(lines)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_interpreter(interpreter)
        self.assertEqual(output.getvalue(),"BooBoo\n")
if __name__ == '__main__':
    unittest.main()