from datetime import datetime
date_str = "5 December 2026"
date_obj = datetime.strptime(date_str, "%d %B %Y")
print(date_obj)

today = datetime.today()
print(today)
new_year = datetime.strptime("1 January 2027", "%d %B %Y")

diff = new_year - today
print(diff)

diff2 = today - datetime.strptime("1 January 1970", "%d %B %Y")
print(diff2)
years = diff2.total_seconds() / (365.2425 * 24 * 60 * 60)
print(f"{years:.2f} years")