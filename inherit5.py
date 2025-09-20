#example of Hybrid inheritence
class ElectronicDevice:
    def __init__(self, brand):
        self.brand = brand

    def display_info(self):
        print(f"The brand name is{self.brand}")


class Phone(ElectronicDevice):
    def display_infO(self):
        print(f"The name of the brand is{self.brand}")



class Camera(ElectronicDevice):
    def display_info(self):
        print(f"This brand of the Camera is:{self.brand}")



class SmartDevice(Phone, Camera):
    
    def __init__(self, brand, screensize):
        super().__init__(brand)
        self.screensize = screensize

    def display_info(self):
        print(f"The smartPhone name is {self.brand}\nScreensize:{self.screensize}")


obj_smart=SmartDevice("Iphone", 67.5)
obj_smart.display_info()


obj_phone=Phone("Nokia")
obj_phone.display_info()


obj_camera=Camera("Sony")
obj_camera.display_info()



