def even_and_odds(n):
    even_count = 0
    odd_count = 0
    for i in range(n+1):
        if i % 2 == 0:
            even_count+=1
        else:
            odd_count+=1
    return (even_count, odd_count)
print(even_and_odds(100))

def factorial(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i
    return fact
print(factorial(5))

def is_empty(items):
    if not items:
        print("List is empty")
    print("List is not empty")
    
lst = [1]
is_empty(lst)

lst1 = [1,2,2,3,3,4,5,6,7,8,9,10]

def cal_mean(n):
    sum = 0
    for i in n:
        sum += i
    return(sum/len(n))
print(cal_mean(lst1))

def cal_median(nums):
    if not nums:
        print("Can't calculate median of empty list")
    ordered = sorted(nums)
    middle = len(ordered)//2

    if len(ordered) % 2 :
        return ordered[middle]
    return (ordered[middle-1] + ordered[middle]) / 2
print(cal_median(lst1))

def cal_mode(nums):
    if not nums:
        raise ValueError("Cannot calculate the mode of an empty list")

    counts = {}
    for num in nums:
        counts[num] = counts.get(num, 0) + 1

    highest_count = max(counts.values())
    return [num for num, count in counts.items() if count == highest_count]
print(cal_mode(lst1))

def cal_range(nums): 
    if not nums:
        raise ValueError("Cannot calculate the mode of an empty list")
    ordered = sorted(nums)
    return (max(ordered)-min(ordered))
print(cal_range(lst1))

import math

def calculate_variance(nums):
    if not nums:
        raise ValueError("Cannot calculate variance of an empty list")

    mean = sum(nums) / len(nums)
    return sum((num - mean) ** 2 for num in nums) / len(nums)
print(calculate_variance(lst1))


def calculate_std(nums):
    return math.sqrt(calculate_variance(nums))
print(calculate_std(lst1))

def greet(name = "Guest" ):
    print("hello,", name)
greet("Alice")
greet()




def show_args(**kwargs):
    details = ", ".join(f"{name}: {value}" for name, value in kwargs.items())
    print(f"Received: {details}")

show_args(name="Alice", age=30, city="New York")

