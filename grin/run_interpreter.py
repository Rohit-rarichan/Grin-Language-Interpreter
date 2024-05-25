from grin.interpreter import GrinInterpreter
from grin.parse_command import parse_command
def run_interpreter(interpreter: GrinInterpreter):
    '''runs interpreter and takes and parses each line from list of tokens'''
    while interpreter.is_running() and interpreter.get_current_line() < len(interpreter.get_tokens()):
        current_line = interpreter.get_tokens()[interpreter.get_current_line()]
        parse_command(current_line, interpreter)

__all__ = [run_interpreter.__name__]