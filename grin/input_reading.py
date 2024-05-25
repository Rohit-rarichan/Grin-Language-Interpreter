class Input:
    def __init__(self, input: str):
        self._input = input
    def return_value(self):
        '''returns value of input from user'''
        return self._input

class Innum(Input):
    def __init__(self, input: str):
        super().__init__(input)
    def return_value(self) -> int or float or None:
        '''returns value of input from user'''
        try:
            if "." in self._input:
                return float(self._input)
            else:
                return int(self._input)
        except:
            print("Not a number.")
            return None


class Instr(Input):
    def __init__(self, input: str):
        super().__init__(input)
    def return_value(self) -> str :
        '''returns value of input from user'''
        return super().return_value()


__all__ = [Instr.__name__, Innum.__name__, Input.__name__]