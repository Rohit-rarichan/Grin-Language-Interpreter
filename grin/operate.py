class Operate:
    def __init__(self, left: 'left value', right: 'right value'):
        self._left = left
        self._right = right
        self._result = 0
    def left(self):
        '''returns left value'''
        return self._left
    def right(self):
        '''returns right value'''
        return self._right
    def result(self):
        '''returns result of operation'''
        return self._result

__all__ = [Operate.__name__]