# 2. მომხმარებელს შეჰყავს რიცხვები, for ით დაბეჭდე მხოლოდ დადებითები და while - ით დაბეჭდე რამდენია დადებითი.

lst = []
i = 0
pos = 0

while True:
    guess = input('შეიყვანე რიცხვები(stop): ')
    if guess == 'stop':
        break

for i in lst:
    if i > 0:
        lst.append(guess)

while i < len(lst):
    pos + 1
    i += 1

print(lst)
print('ამდენი დადებითი რიცხვია სიაში: ', pos)