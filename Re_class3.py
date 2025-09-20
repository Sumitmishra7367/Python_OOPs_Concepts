# find number of square

class Square:
    def __init__(self,no_square):
        self.no_square=no_square

    def number_of_square(self):
        print(f"square => {self.no_square**2}")

Number=int(input("Enter the Number : "))

obj_1=Square(Number)
obj_1.number_of_square()



