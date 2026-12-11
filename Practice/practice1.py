# Завдання 1
def analyze_number():
    n = 479
    hundreds = n // 100
    tens = (n // 10) % 10
    units = n % 10

    digits_sum = hundreds + tens + units
    is_valid = (digits_sum % 2 == 0) and (digits_sum > 10)

    print(f"Завдання 1: n = {n} => сума = {digits_sum}, is_valid = {is_valid}")

# Завдання 2
def count_passed(scores):
    passed_count = 0
    for score in scores:
        if score < 0 or score > 100:
            continue
        if score >= 60:
            passed_count += 1
    return passed_count


# Завдання 3
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def is_passed(self):
        return self.score >= 60

    def __str__(self):
        return f"{self.name}: {self.score}"


def run_student_demo():
    student = Student("Олена", 85)
    print(f"Завдання 3: {student} | {student.is_passed()}")

# Виконання
if __name__ == '__main__':
    analyze_number()

    assert count_passed([95, 55, 105, 74, -5, 60]) == 3
    assert count_passed([0, 59, 101, -10]) == 0
    test_scores = [95, 55, 105, 74, -5, 60]
    print(f"Завдання 2: count_passed({test_scores}) => {count_passed(test_scores)}")
    run_student_demo()