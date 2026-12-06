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

re_pattern = r'apple'
txt3 = 'Apple and banana are fruits. An old cliche says an apple a day a doctor way has been replaced by a banana a day keeps the doctor far far away. '

matches_p = re.findall(re_pattern, txt3, re.I)
print(matches_p)

print(re.findall('[Aa]pple|[Bb]anana', txt3))

regex_pattern = r'\d'
regex_pattern1 = r'\d+'
txt4 = 'This regular expression example was made on December 6,  2019 and revised on July 8, 2021'
print(re.findall(regex_pattern, txt4))
print(re.findall(regex_pattern1, txt4))
