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

def greetings1(name = 'Nikhil'):
    msg = 'Hello ' +name+ ' welcome'
    return msg
print(greetings1())
print(greetings1('Pavan'))

def calculate_age (birth_year,current_year = 2021):
    age = current_year - birth_year
    return age 
print('Age: ', calculate_age(1821,1899))

def weight_of_object (mass, gravity = 9.81):
    weight = str(mass * gravity)+ ' N' # the value has to be changed to string first
    return weight
print('Weight of an object in Newtons: ', weight_of_object(100)) # 9.81 - average gravity on Earth's surface
print('Weight of an object in Newtons: ', weight_of_object(100, 1.62))# gravity on the surface of the Moon

#Arbitrary Number of Arguments

def sum_all_nums(*nums):
    total = 0
    for num in nums:
        total += num
    return total
print(sum_all_nums(2,3,6))
#Default and Arbitrary Number of Parameters in Functions
def gen_grps(team, *args):
    print(team)
    for i in args:
        print(i)
gen_grps('Team-1', 'Asabeneh','Brook','David','Eyob')


def greet(name, location):
    print("Hi there", name, "how is the weather in", location)

greet('Vijaya', 'Siddapura')

my_dict = {"name": "Alice", "location": "New York "}
greet(**my_dict)

def arbitrary_named_args(**args):
    print("I received an arbitrary number of arguments, totaling", len(args))
    print("They are provided as a dictionary in my function:", type(args))
    print("Let's print them:")
    for k, v in args.items():
        print(" * key:", k, "value:", v)
my_dict = {"name": "Alice", "location": "New York "}
arbitrary_named_args(**my_dict)
"""
#Function as a Parameter of Another Function
def square_num(n):
    return n ** n

def do_smthng(f, x):
    return f(x)
print(do_smthng(square_num,3))