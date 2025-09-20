#multi level inheritence
class Vehicle:
    def __init__(self,vehicle_type,make,model,year):
        self.vehicle_type=vehicle_type
        self.make=make
        self.model=model
        self.year=year
        self.isrunning=False
    

    def start_engine(self):
        if not self.isrunning:
            self.isrunning=True
            print("Engine Started!")

    def stop_engine(self):
        if self.isrunning:
            self.isrunning=False
            print("Engine Stopped!")

    def display_info(self):
        print("======Display Vehicle Info============")
        print(f"Vehicle Type is  : {self.vehicle_type}")
        print(f"Vehicle Maker is : {self.make}")
        print(f"Vehicle Model is : {self.model}")
        print(f"Vehicle Year is  : {self.year}")


class Car(Vehicle):
    def __init__(self,vehicle_type,make,model,year,num_doors):
        super().__init__(vehicle_type,make,model,year)
        self.num_doors=num_doors
        self.is_locked=False

    def door_opened(self):
        if not self.is_locked:
            self.is_locked=True
            print("The Door is Opened!")
        else:
            print("The door is locked")

    
    def locked_door(self):
        if self.is_locked:
            self.is_locked=False
            print("the door is locked!")
        else:
            print("the door is already locked!")

    def display_info(self):
        super().display_info()
        print(f"Number of door is {self.num_doors}")
    

class Elctriccar(Car):
    def __init__(self,vehicle_type,make,model,year,num_doors,battery_capacity_kmh):
        super().__init__(vehicle_type,make,model,year,num_doors)
        self.battery_capacity_kmh=battery_capacity_kmh

    def start_engine(self):
        if not self.isrunning:
            self.isrunning=True
            print("Engine Started")
            print(f"The {self.make} is Electric Car of {self.model} of {self.year} has {self.num_doors} doors and battery has {self.battery_capacity_kmh} is Running")
            
