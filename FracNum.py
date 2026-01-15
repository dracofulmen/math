from math import gcd
from factor import factor


class FracNum:
    def __init__(self, *args):
        if len(args) == 0:
            self.numer, self.denom, self.sign, self.factors = 0, 1, 0, {}
        elif len(args) == 1:
            if type(args[0]) is dict:
                num = 1
                den = 1
                for k, v in args[0]:
                    if v > 0:
                        num *= k ** v
                    elif v < 0:
                        den *= k ** (-v)
                self.numer = abs(int(num))
                self.denom = int(den)
                self.factors = args[0]
                self.sign = 1
            elif type(args[0]) is int or type(args[0]) is float:
                self.numer = abs(int(args[0]))
                self.denom = 1
                factDict = factor(args[0])
                self.sign = factDict.pop('sign')
                self.factors = factDict
        else:
            self = FracNum(args[0]) / FracNum(args[1])

    def __add__(self, other):
        if type(other) is FracNum:
            g = gcd(self.denom, other.denom)
            num = int(self.sign * self.numer * other.denom / g + other.sign * other.numer * self.denom / g)
            den = int(self.denom * other.denom / g)
            return FracNum(num, den)
        elif type(other) is int or type(other) is float:
            return FracNum(self.numer * self.sign + int(other * self.denom), self.denom)
        else:
            return NotImplemented

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        return self + -other

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if type(other) is FracNum:
            res = FracNum()
            if self.numer != 0 and other.numer != 0:
                num = self.numer * other.numer
                den = self.denom * other.denom
                g = gcd(num, den)
                num /= g
                den /= g
                res.numer = num
                res.denom = den
                res.sign = self.sign * other.sign
                numfact = factor(num)
                del numfact['sign']
                denfact = factor(den)
                del denfact['sign']
                denfact = {k: v * -1 for k, v in denfact}
                numfact.update(denfact)
                res.factors = numfact
            return res
        elif type(other) is int:
            res = FracNum(other)
            return self * res
        elif type(other) is float:
            res = FracNum(other * self.denom, self.denom)
            return self * res
        else:
            return NotImplemented

    def __rmul__(self, other):
        return self * other

    def __invert__(self):
        if self.numer != 0:
            res = self
            res.numer = self.denom
            res.denom = self.numer
            res.factors = {k: v * -1 for k, v in self.factors}
            return res
        else:
            return None

    def __truediv__(self, other):
        if type(other) is FracNum:
            return self * ~other
        elif type(other) is int or type(other) is float:
            res = FracNum(other)
            return self * ~res
        else:
            return NotImplemented

    def __rtruediv__(self, other):
        if type(other) is FracNum:
            return ~self * other
        elif type(other) is int or type(other) is float:
            res = FracNum(other)
            return ~self * res
        else:
            return NotImplemented

    def __pow__(self, power, modulo=None):
        if power == 0:
            return FracNum(1)
        else:
            res = self
            if power > 0:
                res.numer = self.numer ** power
                res.denom = self.denom ** power
            else:
                res.numer = self.denom ** (-power)
                res.denom = self.numer ** (-power)
            res.factors = {k: v * power for k, v in res.factors}
            if power % 2 == 0 and res.sign == -1:
                res.sign = 1
            return res

    def __mod__(self, other):
        if type(other) is FracNum:
            g = gcd(self.denom, other.denom)
            num = int(self.sign * self.numer * other.denom / g % other.sign * other.numer * self.denom / g)
            den = int(self.denom * other.denom / g)
            return FracNum(num, den)
        elif type(other) is int or type(other) is float:
            return FracNum(self.numer * self.sign % int(other * self.denom), self.denom)
        else:
            return NotImplemented

    def __rmod__(self, other):
        if type(other) is FracNum:
            g = gcd(self.denom, other.denom)
            num = int(other.sign * other.numer * self.denom / g % self.sign * self.numer * other.denom / g)
            den = int(self.denom * other.denom / g)
            return FracNum(num, den)
        elif type(other) is int or type(other) is float:
            return FracNum(int(other * self.denom) % self.numer * self.sign, self.denom)
        else:
            return NotImplemented

    def __neg__(self):
        res = self
        res.sign *= -1
        return res

    def __abs__(self):
        res = self
        if res.sign == -1:
            res.sign = 1
        return res

    def __lt__(self, other):
        if type(other) is FracNum:
            g = gcd(self.denom, other.denom)
            return self.sign * self.numer * other.denom / g < other.sign * other.numer * self.denom / g
        elif type(other) is int or type(other) is float:
            return self.numer * self.sign < other * self.denom
        else:
            return NotImplemented

    def __le__(self, other):
        if type(other) is FracNum:
            g = gcd(self.denom, other.denom)
            return self.sign * self.numer * other.denom / g <= other.sign * other.numer * self.denom / g
        elif type(other) is int or type(other) is float:
            return self.numer * self.sign <= other * self.denom
        else:
            return NotImplemented

    def __eq__(self, other):
        if type(other) is FracNum:
            g = gcd(self.denom, other.denom)
            return self.sign * self.numer * other.denom / g == other.sign * other.numer * self.denom / g
        elif type(other) is int or type(other) is float:
            return self.numer * self.sign == other * self.denom
        else:
            return False

    def __ne__(self, other):
        if type(other) is FracNum:
            g = gcd(self.denom, other.denom)
            return self.sign * self.numer * other.denom / g != other.sign * other.numer * self.denom / g
        elif type(other) is int or type(other) is float:
            return self.numer * self.sign != other * self.denom
        else:
            return True

    def __gt__(self, other):
        if type(other) is FracNum:
            g = gcd(self.denom, other.denom)
            return self.sign * self.numer * other.denom / g > other.sign * other.numer * self.denom / g
        elif type(other) is int or type(other) is float:
            return self.numer * self.sign > other * self.denom
        else:
            return NotImplemented

    def __ge__(self, other):
        if type(other) is FracNum:
            g = gcd(self.denom, other.denom)
            return self.sign * self.numer * other.denom / g >= other.sign * other.numer * self.denom / g
        elif type(other) is int or type(other) is float:
            return self.numer * self.sign >= other * self.denom
        else:
            return NotImplemented

    def __int__(self):
        return int(self.numer / self.denom)

    def __float__(self):
        return float(self.numer / self.denom)
