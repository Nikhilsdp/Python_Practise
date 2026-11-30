"""def add_2_nums(n1, n2):
    return n1 + n2
print(add_2_nums(1,3))

def area_of_cir(r):
    PI = 3.142
    area = PI * r **2
    return area
print(area_of_cir(10))

def add_all_num(*nums):
    total = 0
    for num in nums:
        total += num
    return total
print(add_all_num(1,2,3))

def c_to_f(c):
    return(c * 9/5) + 32
print(c_to_f(100))

def check_season(month):
    if month.lower() in ['september','october','november'] :
        print('The season is Autumn')
    elif month.lower() in ['december', 'january','february']:
        print('The season is Winter')
    elif month.lower() in ['march', 'april','may']:
        print('The season is Spring')
    else:
        print('The season is Summer')
check_season('march')

def cal_slope(x1,y1,x2,y2):
    return (y2 - y1) // (x2-x1)
print(cal_slope(2,3,4,5))


import cmath

def solve_quadratic_eqn(a, b, c):
    if a == 0:
        raise ValueError("a must not be 0; otherwise the equation is not quadratic")

    discriminant = b**2 - 4 * a * c
    sqrt_discriminant = cmath.sqrt(discriminant)

    return (
        (-b + sqrt_discriminant) / (2 * a),
        (-b - sqrt_discriminant) / (2 * a),
    )
print(solve_quadratic_eqn(5,4,3))
"""
def print_list(lst):
    for item in lst:
        print(item)
lst = [1,2,3,4,5,6]
print_list(lst)

def reverse_list(arr):
    print(arr[::-1])
reverse_list([1,2,3])
reverse_list(['a','b','c'])

def add_item(lst,item):
    lst.append(item)
    print(lst)
lst = ['Potato', 'Tomato', 'Mango', 'Milk']
add_item(lst, 'Meat')
def remove_item(lst,item):
    lst.remove(item)
    print(lst)

remove_item(lst, 'Meat')

def sum_of_nums(n):
    sum = 0
    for i in range(n+1):
        sum += i
    return sum
print(sum_of_nums(10))
def sum_of_odds(n):
    sum = 0
    for i in range(n+1):
        if i % 2 != 0:
            sum += i
    return sum
print(sum_of_odds(10))
def sum_of_evens(n):
    sum = 0
    for i in range(n+1):
        if i % 2 == 0:
            sum += i
    return sum
print(sum_of_evens(10))