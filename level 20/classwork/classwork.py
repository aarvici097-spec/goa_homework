# lst = [1,2,3,4,5,6,7,8,9,10]
# total = 0
# i = 0

# while i < len(lst):
#     total += i
#     i += 1
# print('total: ',total)



# lst = []
# while True:

#     guest = input('ჩაწერე რიცხვები ან ჩაწერე Stop თუ გინდა რომ შეჩერდეს პროგრამა : ')
#     lst.append(guest)
#     if int(guest) == 'stop':
#         break
#     else:
#         sum(lst) // len(lst)
# print(lst)



# lst = [1,2,3,4,5,6,7,8,9,10]
# lst2 = []

# for i in lst:
#     if i % 2 != 0:
#         lst2.append(i)
# print(lst2)



lst = [1,2,3,4,5,6,7,8,9,10]

while True:
    guest = int(input('შეიყვანე რიცხვი: '))

    if guest in lst:
        print('already exits.')
    else:
        lst.append(guest)
print(lst)


# lst = [1,2,3,4,5,6,7,8,9,10]
# maxx = 0
# i = 0

# while i < len(lst):
#     if lst[i] > maxx:
#         maxx = i
# print(maxx)
