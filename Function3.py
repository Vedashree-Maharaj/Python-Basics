

def main():
    print("Enter first no:")
    Value1 = int(input())

    print("Enter second no:")
    Value2 = int(input())

    Ret = Addition(Value1, Value2)  #Addition=nameerror
    
    print("Addition is:",Ret)

if __name__ == "__main__":
    main()
