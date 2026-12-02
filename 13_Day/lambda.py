add_2_nums = lambda a,b : a + b
print(add_2_nums(2,3))

print((lambda a,b : a + b)(2,5))

print((lambda x : x ** 3)(3))

mul_var = lambda a,b,c : a ** 2 - 3 * b + 4 * c
print(mul_var(5,5,3))

def power(x):
    return lambda n : x ** n
print(power(2)(3))