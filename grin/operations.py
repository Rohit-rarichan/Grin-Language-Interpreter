from grin.operate import Operate

class Addition(Operate):
    def __init__(self, left: 'left value', right: 'right value'):
        super().__init__(left, right)
    def left(self):
        '''returns the left value'''
        return super().left()
    def right(self):
        '''returns the right value'''
        return super().right()
    def result(self):
        '''returns the result of the operation'''
        self._result = self.left() + self.right()
        return self._result

class Subtraction(Operate):
    def __init__(self, left: 'left value', right: 'right value'):
        super().__init__(left, right)
    def left(self):
        '''returns the left value'''
        return super().left()
    def right(self):
        '''returns the right value'''
        return super().right()
    def result(self):
        '''returns the result of the operation'''
        self._result = self.left() - self.right()
        return self._result

class Multiplication(Operate):
    def __init__(self, left: 'left_value', right: 'right_value'):
        super().__init__(left, right)
    def left(self):
        '''returns the left value'''
        return super().left()
    def right(self):
        '''returns the right value'''
        return super().right()
    def result(self):
        '''returns the result of the operation'''
        self._result = self.left() * self.right()
        return self._result

class Division(Operate):
    def __init__(self, left: 'left value', right: 'right value'):
        super().__init__(left, right)
    def left(self):
        '''returns the left value'''
        return super().left()
    def right(self):
        '''returns the right value'''
        return super().right()
    def result(self):
        '''returns the result of the operation, makes sure int/int returns int'''
        if type(self.left()) == int and type(self.right()) == int:
            self._result = int(self.left()/self.right())
        else:
            self._result = self.left()/self.right()
        return self._result

__all__ = [Division.__name__, Multiplication.__name__, Addition.__name__, Subtraction.__name__]