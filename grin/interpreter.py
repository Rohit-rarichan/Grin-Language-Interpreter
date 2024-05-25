from grin.operations import *
from grin.parsing import parse
from grin.parsing import GrinParseError
from grin.token import GrinTokenCategory
from grin.lexing import GrinLexError

class GrinInterpreter:
    def __init__(self, lines: list):
        '''initializes Grin Interpreter object attributes'''
        self.lines = lines
        self.tokens = []
        self.create_token_list()
        self.variables = {}
        self.current_line = 0
        self.running =  True
        self.sublist = []

    def create_token_list(self):
        '''creates list with list of tokens for each line within'''
        try:
            for tokens in parse(self.lines):
                line = []
                for token in tokens:
                    line.append(token)
                    e = token.kind()
                self.tokens.append(line)
        except GrinParseError as e:
            error = GrinParsingError(e)
            error.print_message()
            self.running = False
        except GrinLexError as e:
            print(str(e))
            self.running = False
    def get_tokens(self) -> list:
        '''returns list of tokens'''
        return self.tokens
    def get_current_line(self) -> int:
        '''returns current line number'''
        return self.current_line
    def is_running(self) -> bool:
        '''returns bool for if grin interpreter is running'''
        return self.running
    def add_to_variable(self, variable: str, value: 'value') -> None:
        '''adds variable to self.variables'''
        self.variables[variable] = value
    def add_variables(self, variable1: str, variable2: str) -> None:
        '''adds one variable value to another to self.variables'''
        if variable2 in self.variables:
            value = self.variables[variable2]
            self.variables[variable1] = value
        else:
            self.variables[variable1] = 0
            self.variables[variable2] = 0
    def print_variable(self, variable: str) -> None:
        '''prints variable to console'''
        if variable in self.variables:
            print(self.variables[variable])
        else:
            self.variables[variable] = 0
            print(self.variables[variable])

    def print_literal(self, literal: 'literal') -> None:
        '''prints literal to console'''
        print(literal)

    def read_input(self) -> str:
        '''reads input from console'''
        inp = input()
        return inp

    def operation_on_variables(self, left: str, right, type: GrinTokenCategory, operation: str) -> None:
        '''adds  right value to left variable'''
        valid_operation = True
        if left in self.variables:
            left_value =  self.variables[left]
        else:
            self.variables[left] = 0
            left_value = 0
        if type == GrinTokenCategory.IDENTIFIER:
            if right in self.variables:
                right_value = self.variables[right]
            else:
                self.variables[right] = 0
                right_value = 0
        else:
            right_value = right
        if operation == '+':
            operation = Addition(left_value, right_value)
        elif operation == '-':
            operation = Subtraction(left_value, right_value)
        elif operation == '*':
            if isinstance(left_value,str) and isinstance(right_value,int)  and right_value<0 :
                print("Error in operation.")
                self.running = False
                valid_operation = False
            elif  isinstance(right_value,str) and  isinstance(left_value, int) and left_value < 0:
                print("Error in operation.")
                self.running = False
                valid_operation = False
            else:
                operation = Multiplication(left_value, right_value)
        else:
            operation = Division(left_value, right_value)
        if valid_operation:
            try:
                result = operation.result()
                self.variables[left] = result
            except:
                print("Error in operation.")
                self.running = False

    def goto_label(self, var: 'variable') -> None:
        '''gos to line specificied by that label'''
        i = 0
        label_found = False
        for tokens in self.tokens:
            if tokens[0].kind().index() == 11 and tokens[0].value() == var:
                self.current_line = i
                label_found = True
                break
            i+=1
        if label_found == False:
            print("Invalid GOTO command.")
            self.running = False

    def goto_variable(self, variable: 'variable') -> None:
        '''gos to line specificied by that variable'''
        if variable in self.variables:
            if type(self.variables[variable]) == int:
                line_num = self.variables[variable]
                self.goto_line(line_num)
            elif type(self.variables[variable]) == str:
                label = self.variables[variable]
                self.goto_label(label)
            else:
                print("Invalid GOTO command.")
                self.running = False
        else:
            print("Invalid GOTO command.")
            self.running = False
    def goto_line(self, line_num: int) -> None:
        '''gos to line specificied by that line number'''
        if self.current_line+line_num <= 0 or self.current_line+line_num >= len(self.lines) or line_num ==0:
            print("Invalid line number.")
            self.running = False
        else:
            self.current_line = self.current_line + line_num

    def go_sub(self):
        '''gos to submethod specificied by that line number'''
        from grin.run_method import run_method
        while len(self.sublist) > 0:
            run_method(self)

__all__ = [GrinInterpreter.__name__]