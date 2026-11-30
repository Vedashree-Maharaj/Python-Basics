class Marvellous:
    No1 = 11 #class varible(it is part of class)
    No2 = 12

    def __init__(self): #self means its only for itself and if there is not self there then it is for everyone
        self.Value1 = 21 #Instance Variable (have to use __init__ method for instance variable[must], instance variable is part of object)
        self.Value2 = 51 

print(Marvellous.No1)
print(Marvellous.No2)

#object / Instance creation
mobj1 = Marvellous()
mobj2 = Marvellous()
mobj3 = Marvellous()

print(mobj1.Value1)
print(mobj2.Value2)