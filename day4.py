# Day 4: Lists and dictionaries

# Q1: Marks statistics.
marks = [78, 92, 65, 88, 81]
print("Average:", sum(marks) / len(marks))
print("Highest:", max(marks))
print("Lowest:", min(marks))

# Q2: Friends and favourite programming languages.
friends = {
    "Riya": "Python",
    "Aman": "Java",
    "Neha": "C++",
    "Rahul": "JavaScript"
}
for name, language in friends.items():
    print(name, "likes", language)

# Q3: Count words in a sentence.
sentence = input("Enter a sentence: ").lower()
counts = {}
for word in sentence.split():
    word = word.strip(".,!?;:")
    if word:
        counts[word] = counts.get(word, 0) + 1
print(counts)

# Q4: Even numbers from 1 to 50.
even_numbers = [n for n in range(1, 51) if n % 2 == 0]
print(even_numbers)
