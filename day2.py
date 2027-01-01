# Day 2: Conditions and loops

# Q1: Even or odd.
n = int(input("Enter a number: "))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")

# Q2: Multiplication table.
n = int(input("Enter a number for its table: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)

# Q3: Sum of numbers from 1 to n.
n = int(input("Enter a positive number: "))
total = 0
for i in range(1, n + 1):
    total += i
print("Sum:", total)

# Q4: Number guessing game.
secret = 7
guess = int(input("Guess the secret number (1-10): "))
while guess != secret:
    guess = int(input("Try again: "))
print("Correct!")
