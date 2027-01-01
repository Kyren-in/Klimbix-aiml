# Day 3: Functions, files and error handling

# Q1: Check whether a number is even.
def is_even(n):
    return n % 2 == 0


# Q2: Find the largest of three numbers without max().
def max_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    else:
        return c


if __name__ == "__main__":
    print(is_even(8))
    print(is_even(7))
    print(max_of_three(12, 19, 5))

    # Q3: Save three goals to a file and read them.
    with open("goals.txt", "w", encoding="utf-8") as file:
        for i in range(1, 4):
            goal = input(f"Enter goal {i}: ")
            file.write(goal + "\n")

    with open("goals.txt", "r", encoding="utf-8") as file:
        print(file.read())

    # Q4: Safe division.
    try:
        a = float(input("First number: "))
        b = float(input("Second number: "))
        print("Result:", a / b)
    except ValueError:
        print("Please enter valid numbers.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
