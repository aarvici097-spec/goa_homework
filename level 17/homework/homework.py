# 1. შექმენი ლისტი და დაბეჭდე ყველა ელემენტი(while loop).

# i = 0

# lst = [1,2,3,4,5,6,7,8,9,10]
# new = []

# while i < len(lst):
#     print(lst[i]) 
#     i += 1


# 2. შექმენი ლისტი და დაბეჭდე მათი ჯამი(არ გამოიყენო sum ფუნქცია)(while loop).


# i = 0
# total = 0
# lst = [1,2,3,4,5,6,7,8,9,10]

# while i < len(lst):
#     total += i
#     i += 1
# print(total)

# 3. შექმენი ლისტი და იპოვე ყველაზე დიდი რიცხვი(არ გამოიყენო max ფუნქცია)(while loop).

# lst = [1,2,3,4,5,6,7,8,9,10]
# big = lst[0]
# it = 0

# while it < len(lst):
#     if lst[it] > big:
#         big = lst[it]
#     it += 1
# print(big)

# 4. შექმენი ლისტი და დაბეჭდე ლისტი უკუღმა(while loop).

# lst = [1,2,3,4,5,6,7,8,9,10]
# i = len(lst) - 1

# while i >= 0:
#     print(lst[i])
#     i -= 1

# 5. შექმენი ლისტი და დაბეჭდე რამდენი ლუწი რიცხვია ლისტში(while loop).

# lst = [1,2,3,4,5,6,7,8,9,10]
# count = 0
# i = 0

# while i < len(lst):
#     if i % 2 == 0:
#         count += 1
#     i += 1
# print(count)

# 6. შექმენი ლისტი და დაბეჭდე ყველა ელემენტი(for loop).

# lst = [1,2,3,4,5,6,7,8,9,10]
# for i in lst:
#     print(i)

# 7. შექმენი ლისტი და იპოვე მათი ჯამი(for loop).

# lst = [1,2,3,4,5,6,7,8,9,10]
# total = 0

# for i in lst:
#     total += i
# print(total)

# 8. შექმენი ლისტი და იპოვე ყველაზე პატარა რიცხვი(არ გამოიყენო max)(for loop).

# lst = [1,2,3,4,5,6,7,8,9,10]
# small = lst[0]
# it = 0

# for i in lst:
#     if lst[it] < small:
#         small = lst[it]
# print(small)

# 9. შექმენი ლისტი და გამოიყენე for loop და len და დაბეჭდე index: value, მაგალითად: 0: 10 ; 1: 20 ..

# lst = [1,2,3,4,5,6,7,8,9,10]
# lst = [1,2,3,4,5,6,7,8,9,10]
# new = []

# for i in range(len(lst)):
#     print(f'{i} : {lst[i]} ')

# 10 შექმენი ლისტი და ახალ ლისტში ჩაამატე მხოლოდ კენტი რიცხვები(for loop).

lst = [1,2,3,4,5,6,7,8,9,10]
new = []

for i in lst:
    if i % 2 != 0:
        new.append(i)
print(new)