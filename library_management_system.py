
class Library:
    def __init__(self):
        self.no_of_books = 0
        self.books = []

    def add_books(self, name):
        self.books.append(name)
        self.no_of_books += 1

    def show_books(self):
        print("Books in library:")
        for book in self.books:
            print(book)

        print("Total number of books:", self.no_of_books)



a = Library()

a.add_books("Python")
a.add_books("HTML")
a.add_books("CSS")

a.show_books()
