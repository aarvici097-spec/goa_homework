# 1. შექმენი ლისტი: for -- დაბეჭდე კვადრატები, while -- შექმენი ახალი ლისტი კვადრატებით

lst = [1,2,3,4,5,6,7,8,9,10]
lst2 = []
lst3 = []
i = 0

for y in lst:
    lst3.append(y ** 2)
print(lst3)

while i <= len(lst):
    lst2.append(i ** 2)
    i += 1

print(lst2)