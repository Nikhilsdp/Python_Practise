try:
    print(10 + '5')
except:
    print('Something went wrong')


"""try:
    name = input('Enter your name:')  
    year_born = int(input('Year you were born:'))
    age = 2026 - year_born
    print(f'You are {name}. And your age is {age}')
except TypeError:
    print('Type error occured')
except ValueError:
    print('Value error occured')
except ZeroDivisionError:
    print('Zero Division error occured')
else :
    print('I usually run with the try block')
finally:
    print('I always run.')

try:
    name = input('Enter your name:')  
    year_born = (input('Year you were born:'))
    age = 2026 - year_born
    print(f'You are {name}. And your age is {age}')
except Exception as e:
    print(e)"""


#Packing and Unpacking Arguments in Python

def sum_of_5_nums(a,b,c,d,e):
    return a+b+c+d+e
lst = [1,2,3,4,5]
print(sum_of_5_nums(*lst))

args = [2,7]
nums = list(range(*args))
print(nums)


countries = ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland']
fin, sw, nor, *rest = countries
print(fin, sw, nor, *rest)

numbers = [1, 2, 3, 4, 5, 6, 7]
one, *middle, last = numbers
print(one, middle, last) 

def un_pe_info(name, country, city, age):
    return f'{name} lives in {country}, {city}. He is {age} years old.'

dct = {'name':'Asabeneh', 'country':'Finland', 'city':'Helsinki', 'age':250}
print(un_pe_info(**dct))

def sum_all(*args):
    s = 0
    for i in args:
        s += i
    return s
print(sum_all(1,2,3,4,5))
print(sum_all(1,2,3,4,5,6))

def person_info(**kwargs):
    for key in kwargs:
        print(f'{key} = {kwargs[key]}')
    return kwargs
print(person_info(name="Asabeneh",
      country="Finland", city="Helsinki", age=250))

#Spreading in Python
lst_one = [1,2,3]
lst_two = [4,5,6,7]
lst = [0, *lst_one, *lst_two]
print(lst)

#Enumerate
for index, item in enumerate([20,30,40]):
    print(index,item)


for index, i in enumerate(countries):
    if i == 'Finland':
        print(f"{i} is found at index {index}")

#Zip
fruits = ['banana', 'orange', 'mango', 'lemon', 'lime']                    
vegetables = ['Tomato', 'Potato', 'Cabbage','Onion', 'Carrot']

fruits_vegs = []

for f, v in zip(fruits, vegetables):
    fruits_vegs.append({'fruit':f, 'veg':v})
print(fruits_vegs)

