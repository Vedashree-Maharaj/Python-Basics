def CheckEven(No):
    if(No % 2 == 0):
        print("Its Even Number") #its not standard programming practice (dont use print statement in standard programming practice either use it in main)
    else:
        print("Its Odd Number")

def main():
    Value = int(input("Enter Number:"))

    CheckEven(Value)

if __name__ == "__main__":
    main()