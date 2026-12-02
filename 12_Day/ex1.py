import random
import string

def random_user_id():
 length = 10
 pool = string.ascii_letters + string.digits + string.punctuation

 random_string = ''.join(random.choices(pool, k=length))
 print(random_string)
random_user_id()

def random_user_id_by_user():
 pool = string.ascii_letters + string.digits
 length = int(input("Enter the length for chars:"))
 ids = int(input("Enter the number of ids:"))
 for _ in range(ids):
  random_string = ''.join(random.choices(pool, k=length))
  print(random_string)

random_user_id_by_user()

def rgb_col_gen():
 integer = random.randint(0,255)
 integer1 = random.randint(0,255)
 integer2 = random.randint(0,255)
 print(f"rgb({integer}, {integer1}, {integer2})")

rgb_col_gen()

