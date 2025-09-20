
class Library:
    def __init__(self, books):
        self.books=books

    def display_books(self):
        print("Books Available in library:")
        for book in self.books:
            print(f" ->{book}")

    def issue_book(self):
        book_name=input("Which Book do you want:")
        if book_name not in self.books:
            print("This book is not Available!")
        else:

            print(f"You can take {book_name} book")
            self.books.remove(book_name)

    def return_book(self):
        book_name=input("Enter the book name:")
        self.books.append(book_name)
        print("Thanks For returning the book!")


def main():
    obj=Library(["Alchemist", "Ikigie", "Surrounded by idiots","laws of Human Nature"])
    while True:
        print("1. Check Books")
        print("2. Book Issue")
        print("3. Book Return")
        print("4. Exit")
        choice=int(input("Enter the choice 1,2,3,4 : "))
        if choice==1:
            
            obj.display_books()
        elif choice==2:
            obj.issue_book()
        elif choice==3:
            obj.return_book()
        elif choice==4:
            break
        else:
            print("invalid choice !")



if __name__=="__main__":
    main()

