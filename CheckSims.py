import random as rn
import pandas as pd


def rollCheckSim(initialDC, diffIncrement=None, hasAdvantage: bool = False, hasDisadvantage: bool = False,
                 maxIterations=None):
    """
    Repeats a difficulty check randomly (known bug: if DC is ever greater than 20, it assumes that the check is now
    impossible regardless of future increments)

    :param initialDC: int or list of ints for the initial DC(s)
    :param diffIncrement: increment for the DC; either int or list of ints
    :param hasAdvantage:
    :param hasDisadvantage:
    :param maxIterations:
    :return:
    """
    if maxIterations is None:
        if diffIncrement is None:
            listDC = initialDC
            if type(initialDC) is int:
                listDC = [initialDC]
            lenDC = len(listDC)
            if hasAdvantage == hasDisadvantage:
                rollNum = 1
                while listDC[min(rollNum, lenDC - 1)] <= 20:
                    roll = rn.randint(1, 20)
                    if roll >= listDC[min(rollNum, lenDC - 1)]:
                        return rollNum
                    rollNum += 1
                return 0
            elif hasAdvantage:
                rollNum = 1
                while listDC[min(rollNum, lenDC - 1)] <= 20:
                    roll1 = rn.randint(1, 20)
                    roll2 = rn.randint(1, 20)
                    if max(roll1, roll2) >= listDC[min(rollNum, lenDC - 1)]:
                        return rollNum
                    rollNum += 1
                return 0
            elif hasDisadvantage:
                rollNum = 1
                while listDC[min(rollNum, lenDC - 1)] <= 20:
                    roll1 = rn.randint(1, 20)
                    roll2 = rn.randint(1, 20)
                    if min(roll1, roll2) >= listDC[min(rollNum, lenDC - 1)]:
                        return rollNum
                    rollNum += 1
                return 0
        else:
            listDC = initialDC
            if type(initialDC) is int:
                listDC = [initialDC]
            lenDC = len(listDC)
            incList = diffIncrement
            if type(diffIncrement) is int:
                incList = [diffIncrement]
            currDC = listDC[0]
            if hasAdvantage == hasDisadvantage:
                rollNum = 1
                while currDC <= 20 and rollNum < lenDC:
                    roll = rn.randint(1, 20)
                    if roll >= currDC:
                        return rollNum
                    else:
                        currDC = incList[rollNum]
                        rollNum += 1
                while currDC <= 20:
                    roll = rn.randint(1, 20)
                    if roll >= currDC:
                        return rollNum
                    else:
                        currDC += incList[(rollNum - lenDC) % len(incList)]
                        rollNum += 1
                return 0
            elif hasAdvantage:
                rollNum = 1
                while currDC <= 20 and rollNum < lenDC:
                    roll1 = rn.randint(1, 20)
                    roll2 = rn.randint(1, 20)
                    if max(roll1, roll2) >= currDC:
                        return rollNum
                    else:
                        currDC = incList[rollNum]
                        rollNum += 1
                while currDC <= 20:
                    roll1 = rn.randint(1, 20)
                    roll2 = rn.randint(1, 20)
                    if max(roll1, roll2) >= currDC:
                        return rollNum
                    else:
                        currDC += incList[(rollNum - lenDC) % len(incList)]
                        rollNum += 1
                return 0
            elif hasDisadvantage:
                rollNum = 1
                while currDC <= 20 and rollNum < lenDC:
                    roll1 = rn.randint(1, 20)
                    roll2 = rn.randint(1, 20)
                    if min(roll1, roll2) >= currDC:
                        return rollNum
                    else:
                        currDC = incList[rollNum]
                        rollNum += 1
                while currDC <= 20:
                    roll1 = rn.randint(1, 20)
                    roll2 = rn.randint(1, 20)
                    if min(roll1, roll2) >= currDC:
                        return rollNum
                    else:
                        currDC += incList[(rollNum - lenDC) % len(incList)]
                        rollNum += 1
                return 0
    else:
        if diffIncrement is None:
            listDC = initialDC
            if type(initialDC) is int:
                listDC = [initialDC]
            lenDC = len(listDC)
            if hasAdvantage == hasDisadvantage:
                rollNum = 1
                while rollNum <= maxIterations:
                    roll = rn.randint(1, 20)
                    if roll >= listDC[min(rollNum, lenDC - 1)]:
                        return rollNum
                    rollNum += 1
                return 0
            elif hasAdvantage:
                rollNum = 1
                while rollNum <= maxIterations:
                    roll1 = rn.randint(1, 20)
                    roll2 = rn.randint(1, 20)
                    if max(roll1, roll2) >= listDC[min(rollNum, lenDC - 1)]:
                        return rollNum
                    rollNum += 1
                return 0
            elif hasDisadvantage:
                rollNum = 1
                while rollNum <= maxIterations:
                    roll1 = rn.randint(1, 20)
                    roll2 = rn.randint(1, 20)
                    if min(roll1, roll2) >= listDC[min(rollNum, lenDC - 1)]:
                        return rollNum
                    rollNum += 1
                return 0
        else:
            listDC = initialDC
            if type(initialDC) is int:
                listDC = [initialDC]
            lenDC = len(listDC)
            incList = diffIncrement
            if type(diffIncrement) is int:
                incList = [diffIncrement]
            currDC = listDC[0]
            if hasAdvantage == hasDisadvantage:
                rollNum = 1
                while rollNum <= maxIterations and rollNum < lenDC:
                    roll = rn.randint(1, 20)
                    if roll >= currDC:
                        return rollNum
                    else:
                        currDC = incList[rollNum]
                        rollNum += 1
                while rollNum <= maxIterations:
                    roll = rn.randint(1, 20)
                    if roll >= currDC:
                        return rollNum
                    else:
                        currDC += incList[(rollNum - lenDC) % len(incList)]
                        rollNum += 1
                return 0
            elif hasAdvantage:
                rollNum = 1
                while rollNum <= maxIterations and rollNum < lenDC:
                    roll1 = rn.randint(1, 20)
                    roll2 = rn.randint(1, 20)
                    if max(roll1, roll2) >= currDC:
                        return rollNum
                    else:
                        currDC = incList[rollNum]
                        rollNum += 1
                while rollNum <= maxIterations:
                    roll1 = rn.randint(1, 20)
                    roll2 = rn.randint(1, 20)
                    if max(roll1, roll2) >= currDC:
                        return rollNum
                    else:
                        currDC += incList[(rollNum - lenDC) % len(incList)]
                        rollNum += 1
                return 0
            elif hasDisadvantage:
                rollNum = 1
                while rollNum <= maxIterations and rollNum < lenDC:
                    roll1 = rn.randint(1, 20)
                    roll2 = rn.randint(1, 20)
                    if min(roll1, roll2) >= currDC:
                        return rollNum
                    else:
                        currDC = incList[rollNum]
                        rollNum += 1
                while rollNum <= maxIterations:
                    roll1 = rn.randint(1, 20)
                    roll2 = rn.randint(1, 20)
                    if min(roll1, roll2) >= currDC:
                        return rollNum
                    else:
                        currDC += incList[(rollNum - lenDC) % len(incList)]
                        rollNum += 1
                return 0


def colCheckSim(initialDC, diffIncrement=None, hasAdvantage: bool = False, hasDisadvantage: bool = False,
                maxIterations: int = 100, sampleSize: int = 1000, colName=None):
    retList = [0 for _ in range(maxIterations + 1)]
    for i in range(sampleSize):
        currNum = rollCheckSim(initialDC, diffIncrement=diffIncrement, hasAdvantage=hasAdvantage,
                               hasDisadvantage=hasDisadvantage, maxIterations=maxIterations)
        retList[currNum] += 1
    retSer = pd.Series(data=retList, name=colName)
    return retSer


def tableCheckSim(hasAdvantage: bool = False, hasDisadvantage: bool = False, maxIterations: int = 100,
                  sampleSize: int = 1000) -> pd.DataFrame:
    pd.set_option('display.max_rows', None)
    pd.set_option('display.max_columns', None)
    frameList = [colCheckSim(initialDC=i, hasAdvantage=hasAdvantage, hasDisadvantage=hasDisadvantage,
                             maxIterations=maxIterations, sampleSize=sampleSize, colName=str(i)) for i in range(1, 21)]
    return pd.DataFrame(frameList).T
