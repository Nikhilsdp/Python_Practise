def is_prime(n):
    if n < 2:
        return False

    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1

    return True
print(is_prime(11))

import keyword


def are_all_unique(items):
    seen = []
    for item in items:
        if item in seen:
            return False
        seen.append(item)
    return True


def are_same_type(items):
    return not items or all(type(item) is type(items[0]) for item in items)


def is_valid_variable_name(name):
    return (
        isinstance(name, str)
        and name.isidentifier()
        and not keyword.iskeyword(name)
    )

print(are_all_unique([1, 2, 3]))
print(are_all_unique([1, 2, 2]))

print(are_same_type([1, 2, 3]))
print(are_same_type([1, "2", 3]))

print(is_valid_variable_name("my_variable"))
print(is_valid_variable_name("2name"))