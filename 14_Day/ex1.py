from functools import reduce

countries = ['India', 'America', 'Russia', 'Ukrain', 'Holland', 'Estonia']

def to_upper(contry):
    country = contry.upper()
    return country
contrie_upper = map(to_upper, countries)
print(list(contrie_upper))

nums = [1,2,3,4,5,6]

squares = map(lambda x : x ** 2, nums)
print(list(squares))


land_countries = filter(lambda country: 'land' in country.lower(), countries)
print(list(land_countries))
land_countries1 = filter(lambda country: len(country) == 6, countries)
print(list(land_countries1))
land_countries2 = filter(lambda country: len(country) >= 6, countries)
print(list(land_countries2))

countries_starting_with_e = filter(lambda country: country.lower().startswith('e'), countries)
print(list(countries_starting_with_e))

even_squares_sum = reduce(
    lambda total, number: total + number,
    map(lambda number: number ** 2, filter(lambda number: number % 2 == 0, nums)),
    0,
)
print(even_squares_sum)

north_european_countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
concatenated_countries = reduce(
    lambda result, country: f'{result}, {country}',
    north_european_countries,
)
country_names, last_country = concatenated_countries.rsplit(', ', 1)
print(f'{country_names}, and {last_country} are north European countries')

