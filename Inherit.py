class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("The Animal Speaks :>")

class Dog(Animal):
    
    def __init__(self, breed):
        self.breed = breed
        
    

    def bark(self):
        print(f"The {self.breed} barks!")

obj_1=Dog("GS")
obj_1.speak()
obj_1.bark()



        