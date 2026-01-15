from math import gcd
from factor import factor


class FactNum:
    def __init__(self, *args):
        if len(args) == 0:
            self.num, self.sign, self.factors = 0, 0, {}
        else:
            if type(args[0]) is dict:
                num = 1
                for k, v in args[0].items():
                    if v > 0:
                        num *= k ** v
                self.num = int(num)
                self.factors = args[0]
                self.sign = 1
            elif type(args[0]) is int or type(args[0]) is float:
                self.num = abs(int(args[0]))
                factDict = factor(args[0])
                self.sign = factDict.pop('sign')
                self.factors = factDict
            elif type(args[0]) is type(FactNum):
                self = FactNum(int(args[0]))

    def __add__(self, other):
        if type(other) is FactNum:
            return FactNum(self.num * self.sign + other.num)
        elif type(other) is int or type(other) is float:
            return FactNum(self.num * self.sign + other)
        else:
            return NotImplemented

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        return self + -other

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if type(other) is FactNum:
            return self.num * self.sign * other.num * other.sign
        elif type(other) is int:
            return self.num * self.sign * other
        elif type(other) is float:
            return self.num * self.sign * int(other)
        else:
            return NotImplemented

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        if type(other) is FactNum:
            return FactNum(self.num * self.sign / (other.num * other.sign))
        elif type(other) is int or type(other) is float:
            res = FactNum(other)
            return self / res
        else:
            return NotImplemented

    def __rtruediv__(self, other):
        if type(other) is FactNum:
            return other / self
        elif type(other) is int or type(other) is float:
            res = FactNum(other)
            return res / self
        else:
            return NotImplemented

    def __pow__(self, power, modulo=None):
        if power == 0:
            return FactNum(1)
        elif power < 0:
            return self.num ** power
        else:
            res = self
            res.num = self.num ** power
            res.factors = {k: v * power for k, v in res.factors}
            if power % 2 == 0 and res.sign == -1:
                res.sign = 1
            return res

    def __mod__(self, other):
        if type(other) is FactNum:
            return FactNum(self.num * self.sign % other.num * other.sign)
        elif type(other) is int or type(other) is float:
            return FactNum(self.num * self.sign % other)
        else:
            return NotImplemented

    def __rmod__(self, other):
        if type(other) is FactNum:
            return FactNum(other.num * other.sign % self.num * self.sign)
        elif type(other) is int or type(other) is float:
            return FactNum(other % self.num * self.sign)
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
        if type(other) is FactNum:
            return self.sign * self.num < other.sign * other.num
        elif type(other) is int or type(other) is float:
            return self.num * self.sign < other
        else:
            return NotImplemented

    def __le__(self, other):
        if type(other) is FactNum:
            return self.sign * self.num <= other.sign * other.num
        elif type(other) is int or type(other) is float:
            return self.num * self.sign <= other
        else:
            return NotImplemented

    def __eq__(self, other):
        if type(other) is FactNum:
            return self.sign * self.num == other.sign * other.num
        elif type(other) is int or type(other) is float:
            return self.num * self.sign == other
        else:
            return False

    def __ne__(self, other):
        if type(other) is FactNum:
            return self.sign * self.num != other.sign * other.num
        elif type(other) is int or type(other) is float:
            return self.num * self.sign != other
        else:
            return True

    def __gt__(self, other):
        if type(other) is FactNum:
            return self.sign * self.num > other.sign * other.num
        elif type(other) is int or type(other) is float:
            return self.num * self.sign > other
        else:
            return NotImplemented

    def __ge__(self, other):
        if type(other) is FactNum:
            return self.sign * self.num >= other.sign * other.num
        elif type(other) is int or type(other) is float:
            return self.num * self.sign >= other
        else:
            return NotImplemented

    def __int__(self):
        return int(self.num)

    def __float__(self):
        return float(self.num)

    def factorSum(self):
        if len(self.factors) == 0:
            return 0
        else:
            for p, n in self.factors.items():
                if len(self.factors) == 1:
                    return FactNum((p ** n - 1) / (p - 1))
                else:
                    factDict = self.factors
                    pFact = FactNum({p: factDict.pop(p)})
                    xFact = FactNum(factDict)
                    return xFact * pFact.factorSum() + xFact.factorSum() * (pFact.factorSum() + pFact)

    def allFactors(self):
        if len(self.factors) == 0:
            return [0]
        elif len(self.factors) == 1:
            for k, v in self.factors.items():
                return [k ** e for e in range(v + 1)]
        else:
            for k, v in self.factors.items():
                yDict = FactNum({key: val for key, val in self.factors.items() if key != k})
                xList = [k ** e for e in range(v + 1)]
                yList = yDict.allFactors()
                # retList = xList.copy()
                retList = []
                for i in xList:
                    retList += list(map(lambda x: x * i, yList))
                retList.sort()
                # while retList[1] == 1:
                #     retList.remove(1)
                return retList
