#Example of Multilevel Inheritence
class Vehicle:
    def __init__(self,Vehicle_type, make, model, year):
        self.vehicle_type=Vehicle_type
        self.make = make
        self.model = model
        self.year = year
        self.is_running = False
        

    def start_engine(self):
        if not self.is_running:
            self.is_running=True
            print("Engine Started!")
        else:
            print("Engine is already started")

    def stop_engine(self):
        if self.is_running:
            self.is_running=False
            print('Engine Stopped!')

            

    def display_info(self):
        print(f"Vehicle type is  : {self.vehicle_type}")
        print(f"Vehicle model is : {self.model}")
        print(f"Vehicle maker is : {self.make}")
        print(f"Vehicle year is : {self.year}")


class Car(Vehicle):
    def __init__(self,vehicle_type, make, model, year, num_door):
        super().__init__(vehicle_type,make, model, year)

        self.num_door = num_door
        self.is_locked = True

    def open_door(self):
        if self.is_locked:
            self.is_locked=False
            print("The door is opened!")
        else:
            print("Door is already opened")

    def lock_door(self):
        if not self.is_locked:
            self.is_locked=True
            print("The door is locked!")

        else:
            print("The door is already locked")

    def display_info(self):
        super().display_info()
        print(f"Number of doors: {self.num_door}")

class ElectricalCar(Car):
    def __init__(self,vehicle_type, make, model, year, num_door,battery_capacity_kwh):
        super().__init__(vehicle_type,make, model, year, num_door)

        self.battery_capacity_kwh = battery_capacity_kwh

    def start_engine(self):
        if not self.is_running:
            self.is_running=True
            print("Engine Started!")
            print(f"The {self.make} is Electric Car of {self.model} of {self.year} has {self.num_door} doors and battery has {self.battery_capacity_kwh} is Running")
        else:
            print("Engine Already Started !")



def main():
    veh=Vehicle("car","Maruti","18th",2019)
    c=Car("Car","Maruti","18th",2019,4)
    ev_car=ElectricalCar("Electric Car","Tesla","2nd",2022,4,75)
    
    while True:
        print("__________Pleae enter the your choice : ___________")
        print("1.Vehicle ")
        print("2. Car " )
        print("3. Electric Car ")
        print("4. Exit The Program")

        choice=int(input("Enter the your choice (_1,2,3,4_) : "))
        if choice==1:
            veh.start_engine()
            veh.stop_engine()
            veh.display_info()

        elif choice==2:
            print("Press_1 : To Start Engine")
            print("Press_2 : To Stop Engine")
            
            selcet=(int(input("Enter you choice : ")))
            if selcet==1:
                print("_____Engine is started____")
            elif selcet==2:
                print("_______Engine is stopped_____")
            else:
                print("Select th correct number!")

            c.open_door()
            c.lock_door()
            c.display_info()
        
        elif choice==3:
            print("Press_1 : To Start Engine")
            print("Press_2 : To Stop Engine")
            
            selcet=(int(input("Enter you choice : ")))
            if selcet==1:
                print("_____Engine is started____")
            elif selcet==2:
                print("_______Engine is stopped_____")
            else:
                print("Select th correct number!")
            
            ev_car.start_engine()
        
        elif choice==4:

            print("Exit The Program ")
            break
        else:
            print("Invalid_Number !")


if __name__=="__main__":
    main()



        



        














