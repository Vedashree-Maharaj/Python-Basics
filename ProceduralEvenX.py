def CheckEven(No):
    if(No % 2 == 0):
        return True #this is correct as per standard programming practice
    else:
        return False

def main():
    Value = int(input("Enter Number:"))

    Ret = CheckEven(Value)

    '''print(Ret) #it prints true and false'''

    if(Ret == True):
        print("Even number")
    else:
        print("Odd number")

if __name__ == "__main__":
    main()