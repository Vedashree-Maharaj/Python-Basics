#Single level inheritance
class Base:
    def __init__(self): #magic method
        print("Inside Base Constructor")

class Derived(Base):
    def __init__(self):
        super().__init__()
        print("Inside Derived Constructor")

dobj = Derived()

