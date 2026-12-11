# 123 # int
# 3.14 # float
# "Hello" # str
# True False # bool

# a = 12
# b = 8
# c = a + b
# print(c)
#
# x = 7 // 3 # 2
# y = 7 % 3 # 1

# student = "John"
# score = 80
# price = 100 / 3
#
# # print("Student:", student, ". ", "Score:", score)
# print(f"Student: {student}. Score: {score}. Price: {price:.2f}")

# has_ticket = True
# is_adult = False
#
# print(has_ticket and is_adult)

# student = input("Enter your name: ")
# score = int(input("Enter your score: "))
#
# is_passed = score >= 48
# if is_passed:
#     if score > 90:
#         grade = "A"
#     elif score > 80:
#         grade = "B"
#     elif score > 75:
#         grade = "C"
#     elif score > 65:
#         grade = "D"
#     elif score > 60:
#         grade = "E"
#     else:
#         grade = "F"
# else:
#     grade = "-"
#
#
# print(f"Student: {student}\nScore: {score}\nGrade: {grade}")


# print(0.1 + 0.2 - 0.3)
# print(f"{0.1 + 0.2:.20f}")
# print(f"{0.3:.20f}")


# numbers = [1, 2, 3.14, False, "Jane"]
# print(numbers[0])
# numbers[1] = 99
# print(numbers)
# print(len(numbers))
#
# student = {"name": "John", "age": 30, "city": "New York"}
# print(student["name"])
# print(student["age"])
#
# conf = ("8080", "user")
# print(conf[0])
#
# set_num = {1, 99, 3, 4, 1, 5, 3}
# print(set_num)

# numbers = [1, 2, 3.14, False, "Jane"]
# for num in numbers:
#     print(num)

# for i in range(1, 5):
#     print(i)

# counter = int(input("Enter a number: "))
# while counter > 0:
#     print(counter)
#     counter -= 1 # counter = counter - 1


# def perimeter(a, b, c = 2):
#     return (a + b) * c
#
# p1 = perimeter(3, 4)
# print(p1)
#
# p2 = perimeter(5, 6)
# print(p2)
#
# p3 = perimeter(7, 8, 3)
# print(p3)


# class Student:
#     def __init__(self, name, age, score):
#         self.name = name
#         self.age = age
#         self.score = score
#
#     def is_adult(self):
#         return self.age >= 18
#
#     def get_grade(self):
#         is_passed = self.score >= 48
#         if is_passed:
#             if self.score >= 90:
#                 grade = "A"
#             elif self.score >= 80:
#                 grade = "B"
#             elif self.score >= 75:
#                 grade = "C"
#             elif self.score >= 65:
#                 grade = "D"
#             elif self.score >= 60:
#                 grade = "E"
#             else:
#                 grade = "F"
#         else:
#             grade = "-"
#
#         return grade
#
# s1 = Student("John", 22, 90)
# s2 = Student("Jane", 17, 85)
#
# print(f"Student {s1.name} ({'adult' if s1.is_adult() else 'minor'}) has grade {s1.get_grade()}")
# print(f"Student {s2.name} ({'adult' if s2.is_adult() else 'minor'}) has grade {s2.get_grade()}")


# # TIME: O(1), SPACE: O(1)
# def sum_formula(n):
#     return (n * (n + 1)) // 2
#
# # n = 999999999999999999999999999999999999999999999999999999999999999999
# # print(sum_formula(n))
#
#
# # TIME: O(N), SPACE: O(1)
# def sum_loop(n):
#     total = 0
#     for i in range(1, n + 1):
#         total += i
#     return total
#
# # n = 50_000_000
# # print(sum_loop(n))
#
#
# # TIME: O(N^2), SPACE: O(1)
# def loop_in_loop(n):
#     for i in range(n):
#         for j in range(n):
#             pass
#     print("Done")
#
# # n = 10_000
# # loop_in_loop(n)


n = 479
d1 = n // 100
d2 = (n // 10) % 10
d3 = n % 10
digits_sum = d1 + d2 + d3
is_valid = digits_sum % 2 == 0 and digits_sum > 10
print(f"Завдання 1: n = {n} => сума = {digits_sum}, is_valid = {is_valid}")


def count_passed(scores):
    count = 0
    for score in scores:
        if score < 0 or score > 100:
            continue
        if score >= 60:
            count += 1
    return count

assert count_passed([60, 100, 0, 59]) == 2
assert count_passed([-10, 101, 50]) == 0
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

student = Student("Олена", 85)
print(f"Завдання 3: {student} | {student.is_passed()}")