from math import gcd
from Sign import sign


class Fraction:
    def __init__(self, *args):
        """
        Initializes the fraction. If there are no arguments, it defaults to 1. If there is one argument, that argument
        is the numerator. Otherwise, the first argument is the numerator and the second is the denominator.

        :param args:
        """
        if len(args) == 0:
            self.numer, self.denom = 1, 1
        elif len(args) == 1:
            self.numer, self.denom = int(args[0]), 1
        else:
            self.numer, self.denom = int(args[0]) * sign(int(args[1])), abs(int(args[1]))
            self.simplify()

    def __add__(self, other):
        """
        Adds this Fraction to another object. Always returns a Fraction. If the other is a float, it converts the float
        to the Fraction with denominator equal to this one's that is closest to that float.
        For example, with n/d being a Fraction and f being a float:
        f = int(f*d)/d

        :param other: number to add to self
        :return: self + other
        """
        if type(other) is Fraction:
            g = gcd(self.denom, other.denom)
            num = int(self.numer * other.denom / g + other.numer * self.denom / g)
            den = int(self.denom * other.denom / g)
            return Fraction(num, den)
        elif type(other) is int or type(other) is float:
            return Fraction(self.numer + int(other * self.denom), self.denom)
        else:
            return NotImplemented

    def __radd__(self, other):
        """
        Reflected version of the addition method.
        :param other: number to add to self
        :return: self + other
        """
        return self + other

    def __sub__(self, other):
        """
        Subtracts another object from this Fraction. Inverts the other then adds them.
        :param other: number to subtract from self
        :return: self + -other
        """
        return self + -other

    def __rsub__(self, other):
        """
        Reflected version of the subtraction method.
        :param other:
        :return:
        """
        return -self + other

    def __mul__(self, other):
        if type(other) is Fraction:
            res = Fraction(self.numer * other.numer, self.denom * other.denom)
            res.simplify()
            return res
        elif type(other) is int:
            res = Fraction(self.numer * other, self.denom)
            res.simplify()
            return res
        elif type(other) is float:
            res = Fraction(other * self.denom, self.denom)
            return self * res
        else:
            return NotImplemented

    def __rmul__(self, other):
        return self * other

    def __invert__(self):
        if self.numer != 0:
            res = Fraction()
            res.numer = self.denom
            res.denom = self.numer
            res.simplify()
            return res
        else:
            return None

    def __truediv__(self, other):
        if type(other) is Fraction:
            return self * ~other
        elif type(other) is int or type(other) is float:
            res = Fraction(other)
            return self * ~res
        else:
            return NotImplemented

    def __rtruediv__(self, other):
        if type(other) is Fraction:
            return ~self * other
        elif type(other) is int or type(other) is float:
            res = Fraction(other)
            return ~self * res
        else:
            return NotImplemented

    def __pow__(self, power, modulo=None):
        if power == 0:
            return Fraction()
        elif power > 0:
            res = Fraction(self.numer ** power, self.denom ** power)
            res.simplify()
            return res
        else:
            res = Fraction(self.denom ** (-power), self.numer ** (-power))
            res.simplify()
            return res

    def __mod__(self, other):
        if type(other) is Fraction:
            g = gcd(self.denom, other.denom)
            num = int(self.numer * other.denom / g % other.numer * self.denom / g)
            den = int(self.denom * other.denom / g)
            return Fraction(num, den)
        elif type(other) is int or type(other) is float:
            return Fraction(self.numer % int(other * self.denom), self.denom)
        else:
            return NotImplemented

    def __rmod__(self, other):
        if type(other) is Fraction:
            g = gcd(self.denom, other.denom)
            num = int(other.numer * self.denom / g % self.numer * other.denom / g)
            den = int(self.denom * other.denom / g)
            return Fraction(num, den)
        elif type(other) is int or type(other) is float:
            return Fraction(int(other * self.denom) % self.numer, self.denom)
        else:
            return NotImplemented

    def __neg__(self):
        res = self
        res.numer *= -1
        return res

    def __abs__(self):
        res = self
        res.numer = abs(res.numer)
        return res

    def __lt__(self, other):
        if type(other) is Fraction:
            g = gcd(self.denom, other.denom)
            return self.numer * other.denom / g < other.numer * self.denom / g
        elif type(other) is int or type(other) is float:
            return self.numer < other * self.denom
        else:
            return NotImplemented

    def __le__(self, other):
        if type(other) is Fraction:
            g = gcd(self.denom, other.denom)
            return self.numer * other.denom / g <= other.numer * self.denom / g
        elif type(other) is int or type(other) is float:
            return self.numer <= other * self.denom
        else:
            return NotImplemented

    def __eq__(self, other):
        if type(other) is Fraction:
            g = gcd(self.denom, other.denom)
            return self.numer * other.denom / g == other.numer * self.denom / g
        elif type(other) is int or type(other) is float:
            return self.numer == other * self.denom
        else:
            return False

    def __ne__(self, other):
        if type(other) is Fraction:
            g = gcd(self.denom, other.denom)
            return self.numer * other.denom / g != other.numer * self.denom / g
        elif type(other) is int or type(other) is float:
            return self.numer != other * self.denom
        else:
            return True

    def __gt__(self, other):
        if type(other) is Fraction:
            g = gcd(self.denom, other.denom)
            return self.numer * other.denom / g > other.numer * self.denom / g
        elif type(other) is int or type(other) is float:
            return self.numer > other * self.denom
        else:
            return NotImplemented

    def __ge__(self, other):
        if type(other) is Fraction:
            g = gcd(self.denom, other.denom)
            return self.numer * other.denom / g >= other.numer * self.denom / g
        elif type(other) is int or type(other) is float:
            return self.numer >= other * self.denom
        else:
            return NotImplemented

    def __int__(self):
        return int(self.numer / self.denom)

    def __float__(self):
        return float(self.numer / self.denom)

    def __str__(self):
        if self.denom == 1:
            return str(self.numer)
        else:
            return str(self.numer) + "/" + str(self.denom)

    def simplify(self):
        """
        Simplifies this Fraction

        :return:
        """
        g = gcd(self.numer, self.denom)
        self.numer = int(self.numer / g)
        self.denom = int(self.denom / g)
        if self.denom < 0:
            self.denom *= -1
            self.numer *= -1
