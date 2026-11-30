from MarvellousLibrary import filterX, mapX, ReduceX

CheckEven = lambda No : (No % 2 == 0)
Increment = lambda No : No+1
Addition = lambda No1,No2 : No1 + No2


def main():
    Data = [13,12,8,10,11,20]
    print("Input data is:",Data)

    FData = list(filterX(CheckEven,Data)) #functionname,iterable
    print("Data after filter:",FData)

    MData = list(mapX(Increment, FData)) #function,iterable 
    print("Data after Map:",MData)

    RData = ReduceX(Addition,MData)
    print("Data after Reduce:",RData)

if __name__ == "__main__":
    main()