#find area of circle
class Circle:
    def __init__(self,radius,circum):
        self.radius=radius
        self.circum=circum

    def area_of_circle(self):
        print(f"The area of circle is : {3.14*self.radius**2}")

    def circum_of_circle(self):
        print(f"The circum of circle : {2*3.14*self.radius}")


Radius=int(input("Enter the radius : "))
obj_1=Circle(Radius,circum=Radius)
obj_1.area_of_circle()
obj_1.circum_of_circle()       