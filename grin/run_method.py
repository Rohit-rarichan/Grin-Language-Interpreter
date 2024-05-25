from grin.interpreter import GrinInterpreter
from grin.parse_command import parse_command
from grin.token import *

def run_method(interpreter: GrinInterpreter):
    '''runs the method and goes back to current line after executing method'''
    while interpreter.is_running():
        current_line = interpreter.get_tokens()[interpreter.get_current_line()]
        if current_line[0].kind().index() == 24 and current_line[0].value() == "RETURN":
            interpreter.current_line = interpreter.sublist[-1]
            interpreter.sublist.pop(-1)
            break
        parse_command(current_line, interpreter)

__all__ = [run_method.__name__]