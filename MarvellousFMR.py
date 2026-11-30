CheckEven = lambda No : (No % 2 == 0)
Increment = lambda No : No+1
Addition = lambda No1,No2 : No1 + No2

def filterX(Task, Elements):
    Result = []  #list() we can also write it like this 

    for no in Elements:
        Ret = Task(no)  #CheckEven(no)

        if(Ret == True):
            Result.append(no)
        
    return Result

def mapX(Task, Elements):
    Result = []

    for no in Elements:
        Ret = Task(no) #Increment(no)
        Result.append(Ret)

    return Result

def ReduceX(Task, Elements):
    sum = 0

    for no in Elements:
        sum = Task(sum,no) 

    return sum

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