class Library:
    def __init__(self,books):
        self.books=books

    def display_books(self):
        print("__books available in library____")
        for book in self.books:
            print(f" => {book}")

    def issue_books(self):
        book_name=input("Enter the book name : ")
        if book_name not in self.books:
            print("The book is not available in library")
        else:
            print(f"You can take book == {book_name} ")
            self.books.remove(book_name)

    def return_books(self):
        book_name=input("Enter the book name : ")
        self.books.append(book_name)
        print(f"Thanks for returning {book_name} book")    

def main():
    obj_1=Library(["Alchemist","Sumit_books","aditya_books","vikash_books"])
    while True:
        print("_____Please select a valid number : ")
        print("1 Display books ")
        print("2 Issue Books")
        print("2. Return Books")
        print("4. Exit ")
    
        choice=int(input("Enter the choice  1,2,3,4  :  "))

        if choice==1:
            obj_1.display_books()
        
        elif choice==2:
            obj_1.issue_books()

        elif choice==3:
            obj_1.return_books()

        elif choice==4:
            print("Exit the program !")
            break
        
        else:
            print("Inavlid Number ! /n___Please enter a valid number ")


if __name__=="__main__":
    main()


