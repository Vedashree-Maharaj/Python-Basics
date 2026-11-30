from abc import ABC,abstractmethod #ABC=Abstract_Base_Class

class Base(ABC):
    @abstractmethod
    def Addition(self,No1,No2):
        pass

class Derived(Base):
    pass

dobj = Derived() #Error