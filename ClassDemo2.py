class Demo:
    def __init__(self): #constructor
        print("Inside constructor")

    def __del__(self): #destructor (it run at the end of the program only)
        print("Inside destructor")

obj1 = Demo() #object creation obj = class name
obj2 = Demo()

print("End of application")