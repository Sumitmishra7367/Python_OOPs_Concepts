 # Example of Single inheritence

class Animal:
    def __init__(self,name,run,jump):
        self.name=name
        self.run=run

    def speek(self):
        print("Rix Animal Speaks")
    
    def run_dog(self):
        print(f"{self.name} run")

    def jump(self):
        print(f"{self.name} jump")

    

class Dog(Animal):
    def __init__(self,name,run,jump,bread):
        super().__init__(name,run,jump)
        self.bread=bread

    def speek (self):
        print("The dog barks")


obj_1=Dog("Dog","100 meter","5 meter","Gs")

obj_1.speek()
obj_1.run_dog()
obj_1.jump()

obj_2=Animal("Dog","100 meter","5 meter",)

obj_2.speek()
obj_2.run_dog()
obj_2.jump()
