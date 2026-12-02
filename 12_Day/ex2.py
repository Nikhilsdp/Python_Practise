import random


def list_of_hexa_colors(count):
    return [
        "#" + "".join(random.choices("0123456789abcdef", k=6))
        for _ in range(count)
    ]


def list_of_rgb_colors(count):
    return [
        f"rgb({random.randint(0, 255)}, {random.randint(0, 255)}, {random.randint(0, 255)})"
        for _ in range(count)
    ]


def generate_colors(color_type, count):
    if color_type.lower() == "hexa":
        return list_of_hexa_colors(count)
    if color_type.lower() == "rgb":
        return list_of_rgb_colors(count)
    raise ValueError("color_type must be 'hexa' or 'rgb'")


print(list_of_hexa_colors(8))
print(list_of_rgb_colors(8))
print(generate_colors("Hexa",2))
print(generate_colors("rgb",2))

def shuffle_list(lst):
    return random.sample(lst, k=len(lst))


def seven_unique_random_numbers():
    return random.sample(range(10), k=7)


lst = [1,2,3,4,5,6]
print(shuffle_list(lst))
print(seven_unique_random_numbers())