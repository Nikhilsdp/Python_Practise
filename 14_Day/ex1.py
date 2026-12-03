countries = ['India', 'America', 'Russia', 'Ukrain', 'Holland']

def to_upper(contry):
    country = contry.upper()
    return country
contrie_upper = map(to_upper, countries)
print(list(contrie_upper))

nums = [1,2,3,4,5,6]

squares = map(lambda x : x ** 2, nums)
print(list(squares))

countries_without_land = filter(lambda country: 'land'  in country.lower(), countries)
print(list(countries_without_land))


