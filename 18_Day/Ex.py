paragraph = 'I love teaching. If you do not love teaching what else can you love. I love Python if you do not love something which can give you all the capabilities to develop an application what else can you love.'
import re
from collections import Counter

words = re.findall(r"[A-Za-z]+", paragraph)
word_counts = Counter(word.lower() for word in words)

most_frequent_word, count = word_counts.most_common(1)[0]
print("AAAAAA:",most_frequent_word, count)

particle_text = (
    "The position of some particles on the horizontal x-axis are "
    "-12, -4, -3 and -1 in the negative direction, 0 at origin, "
    "4 and 8 in the positive direction."
)

points = [int(number) for number in re.findall(r"-?\d+", particle_text)]
distance = max(points) - min(points)

print(points)
print(sorted(points))
print(distance)

import keyword


def is_valid_variable(name):
    pattern = r"^[A-Za-z_][A-Za-z0-9_]*$"
    return bool(re.fullmatch(pattern, name)) and not keyword.iskeyword(name)


print(is_valid_variable("first_name"))
print(is_valid_variable("first-name"))
print(is_valid_variable("1first_name"))
print(is_valid_variable("firstname"))

sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?'''

def clean_text(text):
    text = re.sub(r"[^A-Za-z\s]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def most_frequent_words(text):
    return Counter(re.findall(r"[A-Za-z]+", text)).most_common(3)


cleaned_text = clean_text(sentence)
print(cleaned_text)
print(most_frequent_words(cleaned_text))
