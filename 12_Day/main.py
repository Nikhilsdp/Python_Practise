import mymodule
print(mymodule.generate_full_name('Nikhil', 'Naik'))

from mymodule import generate_full_name as f_name, sum_two_nums as sum_2_nums
print(f_name('Pawan', 'Kalyan'))
print(sum_2_nums(1,2))
