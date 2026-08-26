import json
import os


class Book:
    def __init__(self, title, author, price, stock, sold_copies=0):
        self.title = title
        self.author = author
        self.price = price
        self.stock = stock
        self.sold_copies = sold_copies

    def buy(self, quantity):
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return False

        if quantity <= self.stock:
            self.stock -= quantity
            self.sold_copies += quantity
            total_price = quantity * self.price

            if quantity >= 3:
                total_price *= 0.85
                print(f"Applied 15% bulk discount for {quantity} copies!")

            print(f"Successfully purchased {quantity} copy/copies of '{self.title}'. Total: ${total_price:.2f}")
            return True
        else:
            print(f"Not enough stock for '{self.title}'. Available stock: {self.stock}")
            return False

    def restock(self, quantity):
        if quantity > 0:
            self.stock += quantity
            print(f"Restocked {quantity} copies of '{self.title}'. New stock: {self.stock}")
        else:
            print("Restock quantity must be positive.")

    def change_price(self, new_price):
        if new_price > 0:
            self.price = new_price
            print(f"Updated price of '{self.title}' to ${self.price:.2f}")
        else:
            print("Price must be greater than zero.")

    def display_info(self):
        print(
            f"Title: {self.title:<20} | Author: {self.author:<15} | Price: ${self.price:<7.2f} | Stock: {self.stock:<5} | Sold: {self.sold_copies}")

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "price": self.price,
            "stock": self.stock,
            "sold_copies": self.sold_copies
        }


class BookstoreInventory:
    def __init__(self, data_file="inventory.json"):
        self.data_file = data_file
        self.books = []
        self.load_data()

    def add_book(self, book):
        self.books.append(book)
        self.save_data()

    def get_bestseller(self):
        if not self.books:
            return None
        return max(self.books, key=lambda b: b.sold_copies)

    def display_all(self):
        if not self.books:
            print("No books available in inventory.")
            return
        print("\n" + "=" * 70)
        print("CURRENT BOOKSTORE INVENTORY")
        print("=" * 70)
        for book in self.books:
            book.display_info()
        print("=" * 70 + "\n")

    def save_data(self):
        data = [book.to_dict() for book in self.books]
        with open(self.data_file, "w") as f:
            json.dump(data, f, indent=4)

    def load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "r") as f:
                    data = json.load(f)
                    self.books = [Book(**b) for b in data]
            except json.JSONDecodeError:
                self.books = []


if __name__ == "__main__":
    inventory = BookstoreInventory()


    if not inventory.books:
        inventory.add_book(Book("Intro to CS", "Ahmed", 200.0, 10))
        inventory.add_book(Book("Data Science", "Ali", 300.0, 8))
        inventory.add_book(Book("Algorithms", "Mona", 100.0, 5))

    inventory.display_all()


    inventory.books[0].buy(7)  
    inventory.books[1].buy(5)
    inventory.books[2].buy(3)

    inventory.books[0].restock(3)
    inventory.books[1].change_price(350.0)
    inventory.save_data()


    inventory.display_all()
    bestseller = inventory.get_bestseller()
    if bestseller:
        print(f"🏆 Bestselling Book: '{bestseller.title}' with {bestseller.sold_copies} copies sold.")