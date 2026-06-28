# 4. მომხმარებელს შეჰყავს 5 რიცხვი(while)
#    გამოთვალე საშუალო(for) - ჯამი გაყოფილი რაოდენობაზე.

lst = []
i = 0
total = 0

while i < 5:
    guest = int(input('შეიყვანე რიცხვი: '))
    lst.append(guest)
    i += 1

for y in lst:
    total = sum(lst) // len(lst)

print(total)
