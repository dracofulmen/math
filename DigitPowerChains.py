from LoopChain import methodLoop
import pandas as pd
import numpy as np


def digitLenTable(base, zero_loop_value=1, include_boring=True):
    if include_boring:
        retTable = pd.DataFrame(columns=range(1, base), index=range(1, base + 1), data=None)
        for i in range(1, base + 1):
            for j in range(1, i + 1):
                cellList = methodLoop(j, lambda x: x * j % i)
                if cellList[0] == 0:
                    retTable.loc[i, j] = zero_loop_value
                else:
                    retTable.loc[i, j] = len(cellList)
        return retTable
    else:
        retTable = pd.DataFrame(columns=range(2, base - 1), index=range(3, base + 1), data=None)
        for i in range(3, base + 1):
            for j in range(2, i):
                cellList = methodLoop(j, lambda x: x * j % i)
                if cellList[0] == 0:
                    retTable.loc[i, j] = zero_loop_value
                else:
                    retTable.loc[i, j] = len(cellList)
        return retTable


def digitSumTable(base, include_boring=True):
    if include_boring:
        retTable = pd.DataFrame(columns=range(1, base), index=range(1, base + 1), data=None)
        for i in range(1, base + 1):
            for j in range(1, i + 1):
                retTable.loc[i, j] = sum(methodLoop(j, lambda x: x * j % i))
        return retTable
    else:
        retTable = pd.DataFrame(columns=range(2, base - 1), index=range(3, base + 1), data=None)
        for i in range(3, base + 1):
            for j in range(2, i):
                retTable.loc[i, j] = sum(methodLoop(j, lambda x: x * j % i))
        return retTable
