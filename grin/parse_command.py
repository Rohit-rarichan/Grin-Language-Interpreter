from grin.interpreter import *
from grin.operations import Addition
from grin.input_reading import *
from grin.value_comparing import value_comparing
def parse_command(line: list, interpreter: GrinInterpreter) -> None:
    '''runs grin command one line at a time and does line specific operation'''
    current_token = line[0]
    kind = current_token.kind()
    category = kind.category()
    match category:
        case category.KEYWORD:
            next_token_index = 1
        # case if it is a label
        case category.IDENTIFIER:
            kind = line[2].kind()
            next_token_index = 3
    if kind.index() == 17:
        if line[next_token_index+1].kind().index() == 11:
            interpreter.add_variables(line[next_token_index].value(), line[next_token_index+1].value())
        else:
            interpreter.add_to_variable(line[next_token_index].value(), line[next_token_index+1].value())
        interpreter.current_line += 1
    elif kind.index() == 23:
        if line[next_token_index].kind().index() == 11:
            interpreter.print_variable(line[next_token_index].value())
        else:
            interpreter.print_literal(line[next_token_index].value())
        interpreter.current_line += 1
    #can't test these because they ask and read in user input, tested smaller parts
    elif kind.index() == 13:
        input = interpreter.read_input()
        innum = Innum(input)
        value = innum.return_value()
        if value is not None:
            interpreter.add_to_variable(line[next_token_index].value(), value)
        else:
            interpreter.running = False
        interpreter.current_line += 1
    elif kind.index() == 14:
        input = interpreter.read_input()
        instr = Instr(input)
        value = instr.return_value()
        if value is not None:
            interpreter.add_to_variable(line[next_token_index].value(), value)
        else:
            interpreter.running = False
        interpreter.current_line += 1
    elif kind.index() == 1 or kind.index() == 25 or kind.index() == 21 or kind.index() == 3:
        type = line[next_token_index+1].kind().category()
        value = line[next_token_index+1].value()
        if line[next_token_index+1].kind().index() == 18:
            value = float(value)
        elif line[next_token_index+1].kind().index() == 19:
            value = int(value)
        elif line[next_token_index+1].kind().index() == 20:
            value = str(value)
        operation = ""
        if kind.index() == 1:
            operation = "+"
        elif kind.index() == 25:
            operation = "-"
        elif kind.index() == 21:
            operation = "*"
        else:
            operation = "/"
        interpreter.operation_on_variables(line[next_token_index].value(), value, type, operation)
        interpreter.current_line += 1
    elif kind.index() == 8:
        if  len(line) != 2:
            value1 = line[next_token_index+2]
            comparison_operator = line[next_token_index + 3].kind()
            value2 = line[next_token_index + 4]
            condition = value_comparing(value1, value2, comparison_operator, interpreter)
        else:
            condition = True
        if condition:
            if line[next_token_index].kind().index() == 11:
                variable = line[1].value()
                interpreter.goto_variable(variable)
            elif line[next_token_index].kind().index() == 20:
                variable = line[1].value()
                interpreter.goto_label(variable)
            else:
                line_num = line[next_token_index].value()
                interpreter.goto_line(line_num)
        else:
            interpreter.current_line += 1
    elif kind.index() == 7:
        if len(line) != 2:
            value1 = line[next_token_index+2]
            comparison_operator = line[next_token_index + 3].kind()
            value2 = line[next_token_index + 4]
            condition = value_comparing(value1, value2, comparison_operator, interpreter)
        else:
            condition = True
        if condition:
            interpreter.sublist.append(interpreter.get_current_line() + 1)
            if line[next_token_index].kind().index() == 11:
                variable = line[next_token_index].value()
                interpreter.goto_variable(variable)
            elif line[next_token_index].kind().index() == 20:
                variable = line[next_token_index].value()
                interpreter.goto_label(variable)
            else:
                line_num = line[next_token_index].value()
                interpreter.goto_line(line_num)
            interpreter.go_sub()
        else:
            interpreter.current_line += 1
    elif kind.index() == 5:
        interpreter.running = False
    elif kind.index() == 24 and len(interpreter.sublist) == 0:
            print("No GOSUB FOUND.")
            interpreter.running = False

__all__ = [parse_command.__name__]