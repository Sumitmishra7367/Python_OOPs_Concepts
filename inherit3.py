# Multiple Inheritance with Constructors

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        

    def drive(self):
        print(f"{self.brand} {self.model} is driving on the road!")


class Aircraft:
    def __init__(self, max_altitude):
        self.max_altitude = max_altitude
        
    def fly_car(self):
        print(f"The flying car is flying at {self.max_altitude} feet!")


class FlyingCar(Car, Aircraft):
    def __init__(self, brand, model, max_altitude):
        
        Car.__init__(self, brand, model)
        Aircraft.__init__(self, max_altitude)
        print("FlyingCar Ready for both road and air!")



obj_1 = FlyingCar("Tesla", "Model FC", 30000)

# Accessing methods
obj_1.drive()
obj_1.fly_car()
