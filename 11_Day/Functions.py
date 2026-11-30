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
print(generate_full_name())"""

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

