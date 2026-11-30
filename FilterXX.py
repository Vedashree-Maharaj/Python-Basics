CheckEven = lambda No : (No % 2 == 0) #using lambda

def main():
    Data = [13,12,8,10,11,20]

    print("Input data is:",Data)

    FData = list(filter(CheckEven,Data)) #functionname,iterable

    print("Data after filter:",FData)

if __name__ == "__main__":
    main()