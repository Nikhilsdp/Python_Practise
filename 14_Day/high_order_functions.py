#Function as a Parameter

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
print(closure_res(10))

#Python Decorators
