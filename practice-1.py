n = 479
a = n // 100
b = (n // 10) % 10
c = n % 10

sum = a + b + c

is_valid = (sum % 2 == 0) and (sum > 10)
print(f"Завдання 1: n={n},сума={sum},is_valid={is_valid}")

def count_passed(scores):
    count = 0
    for score in scores:
        if score < 0 or score > 100:
            continue
        if score >= 60:
            count += 1
    return count

assert count_passed([60, 70, 99, 50, 0]) == 3
assert count_passed([-66, 30, 49, 70, 10]) == 1

test_scores = [95, 55, 105, 74, -5, 60]

print(f"Завдання 2: count_passed({test_scores}) => {count_passed(test_scores)}")

class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def is_passed(self):
        return self.score >= 60

    def __str__(self):
        return f"{self.name}: {self.score}"

student = Student("Olena", 85)
print(f"Завдання 3: {student} | {student.is_passed()}")