#find area of triangle

class Triangle:
    def __init__(self,base,height):
        self.base=base
        self.height=height

    def area_of_triangle(self):
        print(f"The area of Triangle is : {1/2*self.base*self.height}")

Base= int(input("Enter the base of triangle : "))   
Height=int(input("ENter the height of triangle : "))

obj_1=Triangle(Base,Height)
obj_1.area_of_triangle()
