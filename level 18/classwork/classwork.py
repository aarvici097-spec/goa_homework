# lst = [1,2,3,4,5,6,7,8,9,10]
# even = []
# i = 0
# while i < len(lst):
#     if lst[i] % 2 == 0:
#        even.append(lst[i])
#     i += 1
# print(even)


# lst = [1,2,3,4,5,6,7,8,9,10]  vera 2
# second = 0
# for i in lst:
#     if i > second:
#         second += i
# print(second)


# lst = [1,2,3,4,5,6,7,8,9,10]
# print(lst[::-1])


# lst = [1,2,3,4,5,6,7,8,9,10]
# total = 0
# for i in lst:
#     print(sum(lst) // len(lst))


# lst = [1,2,3,4,5,6,7,8,9,10]   vera 5
# small = lst[0]
# i = 0
# while i < len(lst):
#     if small < lst[i]:
#         small.append(i)
# print(small)


# num = int(input('შეიყვანეთ რიცხვი : '))  vera6
# num2 = int(input('შეიყვანეთ რიცხვი : '))
# i = 0
# while i < 2:
#     if num > num2:
#         print('num მეტია num2-ზე')
#     elif num2 > num:
#         print('num2 მეტია')
#     else:
#         print('ტოლია')
#     i += 1

# lst = [1,2,3,4,5,6,7,8,9,10]
# new = []

# for i in lst:
#     if i % 2 == 0:
#         new.append(i)
# print(new)

# lst = [1,3,3,4,5,6,7,8,9,10] vera8
# y = 0
# for i in lst:
#     y += i
#     if y == i:
#         y += 1
# print(y)

lst = [1,2,3,4,5,6,7,8,9,10]
for i in lst:
    lst.remove(min)
    lst.remove(max)
print(lst)