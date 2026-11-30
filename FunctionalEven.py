CheckEven = lambda No: (No % 2 == 0)

def main():
    Value = int(input("Enter Number:"))

    Ret = CheckEven(Value) # Ret = (Value % 2 == 0)

    if(Ret == True):
        print("Even number")
    else:
        print("Odd number")

if __name__ == "__main__":
    main()