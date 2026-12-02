numbers = [-4, -3, -2, -1, 0, 2, 4, 6]

print([i for i in numbers if i <= 0])

list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [number for row in list_of_lists for number in row]
print(flat)

tuples = [(i, i ** 0,i ** 1, i ** 2, i ** 3, i ** 4, i ** 5) for i in range(11)]
for item in tuples:
    print("\n",item)

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
lst = [[country.upper(), country[:3].upper(), capital.upper()] for country_group in countries for country, capital in country_group]
print(lst)

lst1 = [{'country': country.upper(), 'city' : city.upper() } for country_group in countries for country, city in country_group]
print(lst1)

names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
strings = [f_name + " " + l_name for name_groups in names for f_name, l_name in name_groups]
print(strings)

slope_and_intercept = lambda x1, y1, x2, y2: (
    (y2 - y1) / (x2 - x1),
    y1 - ((y2 - y1) / (x2 - x1)) * x1,
)
print(slope_and_intercept(1, 3, 2, 5))

