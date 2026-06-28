# 3. შექმენი ლისტი: for -- ლუწები დაბეჭდე, while -- იპოვე ყველაზე დიდი ლუწი


lst = [1,2,3,4,5,6,7,8,9,10]
i = 0
max_even = lst[0]
even = []

for y in lst:
    if y % 2 == 0:
        even.append(y)

while i < len(lst):
    if lst[i] % 2 == 0:
        if lst[i] > max_even:
          max_even = lst[i]
    i += 1

print(lst)
print('ეს არის ლუწები: ', even)
print('ეს არის ყველაზე დიდი ლუწი: ', max_even)