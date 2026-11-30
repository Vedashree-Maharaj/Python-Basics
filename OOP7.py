class Demo:
    #class variables
    Value1 = 10
    Value2 = 20

    #constructor
    def __init__(self):
        self.No1 = 11
        self.No2 = 21

    #instance method
    def fun(self):
        print("Inside Instance method named as fun")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1) #class_name.variable name 
        print(Demo.Value2)

    @classmethod #decorator
    def gun(cls): #class method
        print("Inside class method named as gun")
        # print(Demo.No1) not allowed because its instance variable
        # print(Demo.No2)
        print(cls.Value1) 
        print(cls.Value2)

    @staticmethod
    def sun(): #static method 
        print("Inside Static method named as sun")
        print(Demo.Value1) #it can access class variables but should not access it
        print(Demo.Value2)

Demo.sun()

