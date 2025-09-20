# Example of Hierarchical Inheritence

class Shape:
    def __init__(self,color):
        self.color=color

    def display_info(self):
        print(f"The Shape Color is{self.color}")

    
class Circle(Shape):
    def __init__(self,color,radius):
        super().__init__(color)
        self.radiuus=radius

    def area_of_circle(self):
        print(f"The area of circle is :{3.14*self.radiuus**2}")
        print(f"The circle color is :{self.color}")


class Square(Shape):
    def __init__(self, color,side):
        super().__init__(color)
        self.side=side

    def area_of_square(self):
        print(f"The area  of square is : {self.side**2}")
        print(f"The Square color is :{self.color}")



obj_1=Circle("red",10)
obj_1.area_of_circle()

obj_2=Square("orange",4)
obj_2.area_of_square()

