""">>> print 'hello world'
  File "<python-input-0>", line 1
    print 'hello world'
    ^^^^^^^^^^^^^^^^^^^
SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?
>>> print ('hello world')
hello world
>>> print (age)
Traceback (most recent call last):
  File "<python-input-2>", line 1, in <module>
    print (age)
           ^^^
NameError: name 'age' is not defined
>>> age = 25
>>> print(age)
25
>>> numbers = [1,2,3,4,5]
>>> numbers[5]
Traceback (most recent call last):
  File "<python-input-6>", line 1, in <module>
    numbers[5]
    ~~~~~~~^^^
IndexError: list index out of range
>>> numbers[4]
5
>>> import math
>>> import maths
Traceback (most recent call last):
  File "<python-input-9>", line 1, in <module>
    import maths
ModuleNotFoundError: No module named 'maths'
>>> import math
>>> math.PI
Traceback (most recent call last):
  File "<python-input-11>", line 1, in <module>
    math.PI
AttributeError: module 'math' has no attribute 'PI'. Did you mean: 'pi'?
>>> math.pi
3.141592653589793
>>> users = {'name':'Nikhil', 'age': 250, 'country':'Finlan\'}
>>> users['name']
'Nikhil'
>>> users['countr']
Traceback (most recent call last):
  File "<python-input-15>", line 1, in <module>
    users['countr']
    ~~~~~^^^^^^^^^^
KeyError: 'countr'
>>> users['country']
'Finlan'
>>> 4 + '3'
Traceback (most recent call last):
  File "<python-input-17>", line 1, in <module>
    4 + '3'
    ~~^~~~~
TypeError: unsupported operand type(s) for +: 'int' and 'str'
>>> 4 + 3
7
>>> 4 + int('3')
7
>>> 4 + float('3')
7.0
>>> from math import power
Traceback (most recent call last):
  File "<python-input-21>", line 1, in <module>
    from math import power
ImportError: cannot import name 'power' from 'math' (unknown location)
>>> from math import pow
>>> pow(2,3)
8.0
>>> int('121a')
Traceback (most recent call last):
  File "<python-input-24>", line 1, in <module>
    int('121a')
    ~~~^^^^^^^^
ValueError: invalid literal for int() with base 10: '121a'
>>> 1/0
Traceback (most recent call last):
  File "<python-input-25>", line 1, in <module>
    1/0"""