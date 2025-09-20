from abc import ABC, abstractmethod

class Shape(ABC):   # Abstract class
    @abstractmethod
    def area(self):   # Abstract method
        pass

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    
    def area(self):   # Abstract method ka implementation
        print( 3.14 * self.r * self.r)

# s = Shape()    Error (abstract class ka object nahi ban sakta)
c = Circle(5)
c.area()  # 78.5
