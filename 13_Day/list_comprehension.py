lang = 'Python'

lst = [i for i in lang]
print(type(lst))
print(lst)

nums = [i for i in range(11)]
print(nums)

sqrs = [i * i for i in range(11)]
print(sqrs)

nums1 = [(i, i * i) for i in range(11)]
print(nums1)

even_numbers = [i for i in range(11) if i % 2 == 0]
print(even_numbers)
odd_numbers = [i for i in range(11) if i % 2 != 0]
print(odd_numbers)

numbers = [-8, -7, -3, -1, 0, 1, 3, 4, 5, 7, 6, 8, 10]
pos_even_nums = [i for i in numbers if i % 2 == 0 and i > 0]
print(pos_even_nums)

list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list = [number for row in list_of_lists for number in row]
print(flattened_list)