def even_or_odd(num):
    if num % 2 == 0:
        print("EVEN")
    else:
        print("ODD")


# print("1")
# even_or_odd(int(input()))


def biggest_num(a, b):
    if a > b:
        print("first bigger than second")
    else:
        print("second bigger than first")


# print("2")
# biggest_num(int(input()), int(input()))


def age_question(age):
    if age < 18:
        print("access deny")
    else:
        print("access accept")


# print("3")
# age_question(int(input()))


def age_diapason(age):
    if 20 < age < 31:
        print("you are young!")
    else:
        print("you are too old or too young, go out")


# print("4")
# age_diapason(int(input()))


def input_nums():
    a, b = int(input()), int(input())
    return a, b


def math_operation():
    print("Choose, '+' or '-' : ")
    operation = input()
    if operation == "+":
        a, b = input_nums()
        print(a + b)
    else:
        a, b = input_nums()
        print(a - b)


# print("5")
# math_operation()


def is_it_python():
    str_1 = input()
    if str_1.lower() == 'python':
        print("It's Python!")
    else:
        print("It's not Python...")


# print("6")
# is_it_python()


def diapason_check():
    a = int(input())
    if 10 < a < 21:
        print("It's in diapason [11; 20]")
    elif 0 < a < 11:
        print("It's diapason [1; 10]")
    elif 20 < a < 31:
        print("It's diapason [21; 30]")


# print("7")
# diapason_check()


fruits = ["apple", "bonana", "kiwiwi", "oranjoker", "fear"]


def is_it_fruit_from_fruits_list():
    fruit = input()
    if fruit in fruits:
        print("Yes, it isss")
    else:
        print("Nah, it's not")


# print("8")
# is_it_fruit_from_fruits_list()


def check_str_len():
    user_str = input()
    if len(user_str) <= 10:
        print("It's less than 10 or equal 10!")
    else:
        print("It's bigger than 10...")


# print("9")
# check_str_len()


def marks():
    mark = int(input())
    if mark == 1 or mark == 2:
        print("D")
    elif mark == 3:
        print("C")
    elif mark == 4:
        print("B")
    elif mark == 5:
        print("A")


# print("10")
# marks()


def is_it_in_100():
    num = int(input())
    if 1 <= num <= 100:
        print("Yes, it is!")
    else:
        print("Unfortunately, it's not")


# print("11")
# is_it_in_100()


def even_or_5():
    num = int(input())
    if num % 2 == 0:
        print("Even!")
    elif num % 5 == 0:
        print("Multiple of 5!")


# print("12")
# even_or_5()


def positive_or_negative():
    num = float(input())
    if num >= 0:
        print("it's positive! Yes, zero is positive too!")
    elif num < 0:
        print("it's negative...")


# print("13")
# positive_or_negative()


def age_condition():
    age = int(input())
    if 12 < age < 18 or age > 65:
        print("the cost is lower for you!")
    else:
        print("sorry, full cost")


print("14")
age_condition()
