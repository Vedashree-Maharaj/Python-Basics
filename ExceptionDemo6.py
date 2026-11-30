def main():
    Ans = 0

    try:
        print("Enter first number:")
        No1= int(input())

        print("Enter second number:")
        No2= int(input())

        Ans = No1 / No2

        print("Division is sucessful")
    
    except ZeroDivisionError as zobj: #specific except block
        print("Exception occured due to second operand is zero:", zobj)

    except ValueError as vobj: #specific except block
        print("Exception occured due to invalid data type:",vobj)

    except Exception as eobj: #generic except block
        print("Exception occured:",eobj)

    finally: 
        print("Inside finally block")

    print("Result is :", Ans)

if __name__ == "__main__":
    main()