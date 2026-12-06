import re
txt = 'I love to teach Python and JavaScript'

match = re.match('i love to teach', txt, re.I)
print(match)

span = match.span()
print(span)

start, end = span
print(start, end)

txt1 = '''Python is the most beautiful 
language that a human being has ever created.
I recommend python for a first programming language'''

match1 = re.search('first', txt1, re.I)
print(match1)
print(match1.span())

match2 = re.findall('language', txt1, re.I)
print(match2)

match3 = re.findall('python', txt1, re.I)
print(match3)
match4 = re.findall('Python|python', txt1, re.I)
print(match4)
match5 = re.findall('[Pp]ython', txt1, re.I)
print(match3)

match_replaced = re.sub('Python|python', 'Javascript', txt1, re.I)
print(match_replaced)

txt2 = '''%I a%m te%%a%%che%r% a%n%d %% I l%o%ve te%ach%ing.
T%he%re i%s n%o%th%ing as r%ewarding a%s e%duc%at%i%ng a%n%d e%m%p%ow%er%ing p%e%o%ple.
I fo%und te%a%ching m%ore i%n%t%er%%es%ting t%h%an any other %jobs.
D%o%es thi%s m%ot%iv%a%te %y%o%u to b%e a t%e%a%cher?'''
print(re.sub('%', '', txt2))

print(re.split('\n', txt1))