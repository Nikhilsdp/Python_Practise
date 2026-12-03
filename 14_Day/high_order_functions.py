"""#Function as a Parameter

def sum_nums(nums):
    return sum(nums)

def h_o_f(f, lst):
    summation = f(lst)
    return summation
res = h_o_f(sum_nums, [1,2,3,4])
print(res)

#Function as a Return Value
def square(x):
    return x ** 2

def cube(x):
    return x ** 3

def absolute(x):
    if x >= 0:
        return x
    else :
        return -(x)

def high_o_f(type):
    if type == 'square':
        return square
    elif type == 'cube':
        return cube
    elif type == 'absolute':
        return absolute

result = high_o_f('square')
print(result(3))
result = high_o_f('cube')
print(result(3))
result = high_o_f('absolute')
print(result(-3))

#Python Closures
def add_ten():
    ten = 10
    def add(num):
        return num + ten
    return add
closure_res = add_ten()
print(closure_res(10))"""

#Python Decorators
def greetings():
    return 'Welcome to python'

def uppercase_decorator(function):
    def wrapper():
        func = function()
        make_uppercase = func.upper()
        return make_uppercase
    return wrapper

g = uppercase_decorator(greetings)
print(g())

def split_string_decorator(function):
    def wrapper():
        func = function()
        splitted_string = func.split()
        return splitted_string
    return wrapper

@split_string_decorator
@uppercase_decorator
def greet():
    return 'hello world'
print(greet())

def deco_with_param(function):
    def wr_acc_param(para1, para2, para3):
        function(para1, para2, para3)
        print("I live in {}".format(para3))
    return wr_acc_param

@deco_with_param
def print_f_name(f_name, l_name, country):
    print("I am {} {}. I love to teach." .format(f_name, l_name))

print_f_name('Pawan', 'Kalyan', 'India')

#Built-in Higher Order Functions

#map()
nums = [1, 2, 3, 4, 5]
def square(x):
    return x ** 2
num_sqr = map(square, nums)
print(list(num_sqr))
num_sqr1 = map(lambda x : x ** 3, nums)
print(list(num_sqr1))

names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']

name_upper = map(lambda name : name.upper(), names)
print(list(name_upper))

def is_even(num):
    if num % 2 == 0:
        return True
    return False
even_nums = filter(is_even, nums)
print(list(even_nums))

from functools import reduce
numbers_str = ['1', '2', '3', '4', '5']
def add_two_nums(x, y):
    return int(x) + int(y)

total = reduce(add_two_nums, numbers_str)
print(total)