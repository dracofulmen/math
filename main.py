import CheckSims
from DigitPowerChains import digitLenTable
from DigitPowerChains import digitSumTable
import FactNum as fn
import DivRule as dr
import modMath as mm

'''loopList = []
stop = 1000000
for i in range(1, stop):
    currentLoop = []
    currentValue = i
    while currentValue not in currentLoop and currentValue not in loopList and currentValue != 1 and currentValue <= stop:
        currentLoop.append(currentValue)
        currentValue = int(FactNum(currentValue).factorSum())
    if currentValue != 1 and currentValue not in loopList and currentValue <= stop and currentValue == \
            currentLoop[0]:
        print(str(currentLoop))
        loopList += currentLoop
print(str(loopList))'''

# for i in range(1, 30):
# print(str(FactNum(i).allFactors()))
# print(str(int(FactNum(14316).factorSum())))
# print(str(int(FactNum(19116).factorSum())))
# print(str(int(FactNum(31704).factorSum())))
# digitLenTable(200,zero_loop_value=0,include_boring=False).to_csv(r'digitLenFile.csv',index_label='Base')
# digitSumTable(200,include_boring=False).to_csv(r'digitSumFile.csv',index_label='Base')


# print(str(digitLenTable(20)))
# print(str(dr.baseWiseReduce(10,-20,71)))

for i in range(2, 2022):
    if i % 43 == 1 or i % 47 == 1:
        maxExp = 23 * 2 * 7 * 47 * 43 * 3 + 1
        loopLen = mm.loopSigPowLen(i, maxExp, 2021)
        print("for num " + str(i) + ": " + str(loopLen))
