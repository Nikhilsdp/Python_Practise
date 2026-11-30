"""def generate_full_name():
    f_name = 'Nikhil'
    l_name = 'Naik'
    space = ' '
    full_name = f_name + space + l_name
    print(full_name)
generate_full_name()

def generate_full_name():
    f_name = 'Nikhil'
    l_name = 'Naik'
    space = ' '
    full_name = f_name + space + l_name
    return full_name
print(generate_full_name())

#Function with Parameters
def greetings(name):
    message = name + ', welcome to Python for Everyone!'
    return message
print(greetings('Nikhil'))

def add_ten(num):
    ten = 10
    return num + ten
print(add_ten(90))

def square_num(x):
    return x ** x
print(square_num(2))

def area_of_circle(radius):
    PI = 3.14
    area = PI * radius ** 2
    return area
print(area_of_circle(10))

def sum_of_nums(n):
    total = 0
    for i in range(n+1):
        total+=i
    return total
print(sum_of_nums(10))
"""
def print_full_name(f_name, l_name):
    space = ' '
    full_name = f_name + space + l_name
    return full_name
print(print_full_name('Pavan', 'Naik'))

def add_two_numbers (num1, num2):
    total = num1 + num2
    return total
print(add_two_numbers( 3, 2))

def is_even(n):
    if n % 2 == 0:
        return True
    return False
print(is_even(10))

def find_even_num(n):
    evens = []
    for i in range(n + 1):
        if i % 2 == 0:
            evens.append(i)
    return evens
print(find_even_num(10))