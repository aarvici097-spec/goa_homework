# 2.  შექმენი ლისტი:
#     for ციკლით გამოყავი ლუწები
#     while ციკლით გამოყავი კენტები

lst = [1,2,3,4,5,6,7,8,9,10]
lst_even = []
lst_odd = []
y = 0

for i in lst:
    if i % 2 == 0:
        lst_even.append(i)

while y < len(lst):
    if y % 2 != 0:
        lst_odd.append(y)
    y += 1

print(lst)
print('ეს არის ლუწები: ')
print(lst_even)
print('ეს არის კენტები: ')
print(lst_odd)