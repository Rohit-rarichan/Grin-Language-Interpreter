from grin.token import *
from grin.interpreter import GrinInterpreter
def value_comparing(value1: GrinToken, value2: GrinToken, comparison_operator: GrinTokenKind, interpreter: GrinInterpreter) -> bool:
    '''compares values using comparison operators and returns True or False'''
    if value1.kind().index() == 11:
        if value1.value() in interpreter.variables:
            value1 = interpreter.variables[value1.value()]
        else:
            value1 = 0
            interpreter.variables[value1] = 0
    else:
        value1 = value1.value()
    if value2.kind().index() == 11:
        if value2.value() in interpreter.variables:
            value2 = interpreter.variables[value2.value()]
        else:
            value2 = 0
            interpreter.variables[value2] = 0
    else:
        value2 = value2.value()

    try:
        if comparison_operator.index() == 6:
            return value1 == value2
        elif comparison_operator.index() == 9:
            return value1 > value2
        elif comparison_operator.index() == 10:
            return value1 >= value2
        elif comparison_operator.index() == 15:
            return value1 < value2
        else:
            return value1 <= value2
    except:
        print("Error in comparison.")
        interpreter.running = False


__all__ = [value_comparing.__name__]