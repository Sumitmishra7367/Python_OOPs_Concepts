class Car:
    def __init__(self,make,model):
            self.make=make
            self.model=model
            self.__fuellevel=100
            self.__is_engine_on=False


    def __check_fuel(self):
        return self.__fuellevel>0

        
    def start_engine(self):
        
        if not self.__is_engine_on:
                self.__is_engine_on=True
                print("The engine Started!")
        else:
            print("The Engine already started!")
           
    def stop_engine(self):
          if self.__is_engine_on:
                self.__is_engine_on=False
                print("The engine stopped!")


    def drive(self):
        if  self.__fuellevel==0:
            print("You can't Drive Fuel is Empty")
        elif not self.__check_fuel():
             print("YOu can't drive")
        else:
            print("You can drive")

    def refuel(self):
        if not self.__fuellevel>0:
            print(" refuel!")
        else:
            print("Enough Fuel in the tank")

def main():
    obj_1=Car("Tesla","Fc")

    while True:
        print("1. Start engine! ")
        print("2. Stop engine!")
        print("3. drive !")
        print("4. Refuel!")
        print("5. Exit ")

        choice=int(input("Enter the choice (1,2,3,4) : "))

        if choice==1:
            obj_1.start_engine()

        elif choice==2:
             obj_1.stop_engine()
        elif choice==3:
             obj_1.drive()
        elif choice==4:
             obj_1.refuel()

        elif choice==5:
            print("Exit the Program!")
            break
        else:
             print("Invalid Number ! ")

if __name__=="__main__":
    main()        






