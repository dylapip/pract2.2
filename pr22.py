import pickle
import os

FILE_NAME = "library_data.pkl"

def save_data(library):
    try:
        with open(FILE_NAME, "wb") as f:
            pickle.dump(library, f)
    except Exception as e:
        print("oшибка сохранения ", e)

def load_data():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "rb") as f:
                return pickle.load(f)
        except Exception:
            print("oшибка загрузки")
    return Library()
#
class Book:
    def __init__(self, title, author):
        self.__title = title
        self.__author = author
        self.__is_taken = False

    def get_title(self):
        return self.__title

    def is_taken(self):
        return self.__is_taken

    def take(self):
        if not self.__is_taken:
            self.__is_taken = True
            return True
        return False

    def return_book(self):
        self.__is_taken = False

    def __str__(self):
        status = "выдана" if self.__is_taken else "доступна"
        return f"{self.__title} - {self.__author} ({status})"
#
class Person:
    def __init__(self, name):
        self._name = name

    def get_name(self):
        return self._name

    def menu(self, library):
        pass  
#
class User(Person):
    def __int__(self, name):
        super().__init__(name)
        self.__taken_books = []

    def take_book(self, book, library):
        if book.take():
            self.__taken_books.append(book)
            print("книга взята")
            save_data(library)
        else:
            print("книга уже выдана")

    def return_book(self, book, library):
        if book in self.__taken_books:
            book.return_book()
            self.__taken_books.remove(book)
            print("книга возвращена")
            save_data(library)
        else:
            print("нет этой книги")

    def show_my_books(self):
        if not self.__taken_books:
            print("нет книг")
        else:
            for book in self.__taken_books:
                print(book)

    def menu(self, library):
        while True:
            print("Пользователь")
            print("1 посмотреть доступные книги")
            print("2 взять книгу")
            print("3 вернуть книгу")
            print("4 мои книги")
            print("0 выход")

            choice = input("выбор: ")

            if choice == "1":
                library.show_available_books()

            elif choice == "2":
                title = input("введите название книги: ")
                book = library.find_book(title)
                if book:
                    self.take_book(book, library)
                else:
                    print("книга не найдена")

            elif choice == "3":
                title = input("введите название книги: ")
                book = library.find_book(title)
                if book:
                    self.return_book(book, library)

            elif choice == "4":
                self.show_my_books()

            elif choice == "0":
                break
#
class Librarian(Person):
    def menu(self, library):
        while True:
            print("Библиотекарь")
            print("1 добавить книгу")
            print("2 удалить книгу")
            print("3 зарегистрировать пользователя")
            print("4 список пользователей")
            print("5 список книг")
            print("0 выход")

            choice = input("выбор: ")

            if choice == "1":
                title = input("название: ")
                author = input("ввтор: ")
                library.add_book(Book(title, author))

            elif choice == "2":
                title = input("Название: ")
                library.remove_book(title)

            if choice == "3":
                name = input("имя пользователя: ")
                library.add_user(User(name))

            elif choice == "4":
                library.show_users()

            elif choice == "5":
                library.show_books()

            elif choice == "0":
                break
#
class Library:
    def __init__(self):
        self.__books = []
        self.__users = []

    def add_book(self, book):
        self.__books.append(book)
        print("книга добавлена")
        save_data(self)

    def remove_book(self, title):
        for book in self.__books:
            if book.get_title() == title:
                self.__books.remove(book)
                print("книга удалена")
                save_data(self)
                return
        print("книга не найдена")

    def add_user(self, user):
        self.__users.append(user)
        print("пользователь добавлен")
        save_data(self)

    def show_books(self):
        if not self.__books:
            print("нет книг")
        else:
            for book in self.__books:
                print(book)

    def show_available_books(self):
        available = [book for book in self.__books if not book.is_taken()]
        if not available:
            print("нет доступных книг")
        else:
            for book in available:
                print(book)

    def show_users(self):
        if not self.__users:
            print("нет пользователей")
        else:
            for user in self.__users:
                print(user.get_name())

    def find_book(self, title):
        for book in self.__books:
            if book.get_title() == title:
                return book
        return None

    def find_user(self, name):
        for user in self.__users:
            if user.get_name() == name:
                return user
        return None
#
def main():
    library = load_data()

    while True:
        print("Выберите роль")
        print("1 библиотекарь")
        print("2 пользователь")
        print("0 выход")

        role = input("ваш выбор: ")

        if role == "1":
            name = input("введите имя библиотекаря: ")
            librarian = Librarian(name)
            librarian.menu(library)

        elif role == "2":
            name = input("введите имя: ")
            user = library.find_user(name)

            if not user:
                print("пользователь не найден")
                continue

            user.menu(library)

        elif role == "0":
            save_data(library)
            print("данные сохранены. в ыход")
            break

if __name__ == "__main__":
    main() 


