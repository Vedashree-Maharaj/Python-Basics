from Marvellous import Addition, Subtraction

def main():
    print("Enter first no:")
    Value1 = int(input())

    print("Enter second no:")
    Value2 = int(input())

    Ret = Addition(Value1, Value2)      
    print("Addition is:",Ret)

    Ret = Subtraction(Value1, Value2)  #Error
    print("Subtraction is:", Ret)

if __name__ == "__main__":
    main()