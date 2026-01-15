import modMath as mods
from LoopChain import methodLoop


def baseWiseReduce(base: int, coeff: int, num: int) -> int:
    """
    Finds the basewise reduction of a positive integer n (num) in base b (base) with coefficient m (coeff).
    This is numerically equal to (n-mod(n,b))/b + mod(n,b) * m.

    :param base: base to use for the basewise reduction
    :param coeff: coefficient to use for the basewise reduction
    :param num: number to use for the basewise reduction
    :return: basewise reduction
    """

    return int((num - (num % base)) / base) + (num % base) * coeff


def finalBaseWiseReduce(base: int, coeff: int, num: int):
    """
    Finds the final basewise reduction of a positive integer n (num) in base b (base) with coefficient m (coeff).

    :param base: base to use for the basewise reduction
    :param coeff: coefficient to use for the basewise reduction
    :param num: number to use for the basewise reduction
    :return: final basewise reduction
    """
    reductionList = methodLoop(num, lambda x: baseWiseReduce(base, coeff, x))
    if reductionList is None:
        return None
    else:
        return min(reductionList)


