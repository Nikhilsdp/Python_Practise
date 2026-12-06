import re
txt = 'I love to teach Python and JavaScript'

match = re.match('i love to teach', txt, re.I)
print(match)

span = match.span()
print(span)

start, end = span
print(start, end)