from functools import reduce

CheckEven = lambda No : (No % 2 == 0)
Increment = lambda No : No+1
Addition = lambda No1,No2 : No1 + No2

def main():
    Data = [13,12,8,10,11,20]
    print("Input data is:",Data)

    FData = list(filter(CheckEven,Data)) #functionname,iterable
    print("Data after filter:",FData)

    MData = list(map(Increment, FData)) #function,iterable 
    print("Data after Map:",MData)

    RData = reduce(Addition,MData)
    print("Data after Reduce:",RData)

if __name__ == "__main__":
    main()

''' filter = 1 parameter and boolean Value
    map = 1 parameter and non boolean Value
    reduce = accept 2 parameter and return 1 value'''