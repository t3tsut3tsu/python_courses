from math import pi


# 1
def calculate_area(r):
    return (pi * r) ** 2


print(calculate_area(5))
print(calculate_area(8))
print(calculate_area(10))


# 2
def is_even(x):
    return True if x % 2 == 0 else False


print(is_even(4))
print(is_even(7))


# 3
def greet_user(name="guest"):
    print("Greeting, " + name)


greet_user('Petya')


# 4
def calculate_discount(total, discount):
    return round(total - (total * discount / 100))


print(calculate_discount(1000, 10))

total_score = 0


# 5
def update_score(total_score, score):
    total_score += score
    return total_score


print(update_score(total_score, 10))
print(update_score(total_score, 20))
print(update_score(total_score, 30))
print(update_score(total_score, 40))


# 6
def square(x):
    return x ** 2


def cube(x):
    return x ** 3


def calculate_result(x):
    return square(x) + cube(x)


print(calculate_result(2))
print(calculate_result(12))


# 7
def create_person(name, age):
    return name + ", " + str(age)


print(create_person(name="Ivan", age=54))
print(create_person(name="Igor", age=50))
print(create_person(name="Egor", age=30))
print(create_person(name="Mary", age=43))
