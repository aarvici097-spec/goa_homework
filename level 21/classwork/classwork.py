# 1. მომხმარებელს შეჰყავს რიცხვები მანამ, სანამ არ დაწერს 'stop' - ს.
#    შეინახე ისინი ლისტში და ბოლოს:
#     დაბეჭდე ყველა რიცხვი(for)
#     იპოვე მაქსიმუმი(while)
#     იპოვე ჯამი(for)

lst = []


while True:

    guest = input('შეიყვანე რიცხვები ხოლო გასაჩერებლად დაწერე stop: ')

    if guest == 'stop':
        break
    else:
        lst.append(guest)

for i in lst:
    print(i)
i = 0
maxx = lst[0]

while i < len(lst):
    if lst[i] > maxx:
        maxx = lst[i]
    i += 1

for i in lst:
    i += lst

print(lst)
