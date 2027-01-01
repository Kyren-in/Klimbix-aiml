# Day 5: Classes and objects

# Q1: Bank account.
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
        else:
            print("Enter a positive amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a positive amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount

    def show_balance(self):
        print("Balance:", self.balance)


# Q2: Rectangle.
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


# Q3: Student objects.
class Student:
    def __init__(self, name, skills):
        self.name = name
        self.skills = skills


if __name__ == "__main__":
    account = BankAccount(1000)
    account.deposit(500)
    account.withdraw(300)
    account.withdraw(2000)
    account.show_balance()

    rectangle = Rectangle(8, 5)
    print("Area:", rectangle.area())
    print("Perimeter:", rectangle.perimeter())

    students = [
        Student("Riya", ["Python", "HTML"]),
        Student("Aman", ["Java", "SQL"]),
        Student("Neha", ["C++", "CSS"])
    ]
    for student in students:
        print(student.name, "-", ", ".join(student.skills))
