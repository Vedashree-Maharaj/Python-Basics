import Marvellous as MI # module_name as alias


def main():
    print("Enter first no:")
    Value1 = int(input())

    print("Enter second no:")
    Value2 = int(input())

    Ret = MI.Addition(Value1, Value2) 
        
    print("Addition is:",Ret)

if __name__ == "__main__":
    main()