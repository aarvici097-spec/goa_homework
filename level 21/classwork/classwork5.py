# 1. მომხმარებელს შეჰყავს რიცხვები მანამ, სანამ არ დაწერს 'stop' - ს.
#    დაბეჭდე ყველა რიცხვი(for)
#    დაბეჭდე მინიმუმი(while)

lst = []
i = 0

while True:
    guess = input('Enter number(or stop): ')
    if guess == 'stop':
        break
    lst.append(int(guess))

minn = lst[0]

for y in lst:
    print(y)

while i < len(lst):
    if i < lst[minn]:
        minn = i
    i += 1

print(lst)
print('ეს არის სიაში ყველაზე პატარა რიცხვი: ', minn)