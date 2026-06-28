# 3. კომპიუტერს აქვს რიცხვების სია.
#    მომხმარებელმა უნდა გამოიცნოს ერთ-ერთი რიცხვი:
#    while ციკლით გააგრძელე თამაში 
#    for ციკლით შეამოწმე არის თუ არა სიაში


computer = [2, 15, 4, 20]

print('მოგესალმებით რიცხვების გამოცნობის თამაშში!!')

while True:
    guest = int(input('შეიყვანე რიცხვი გამოსაცნობად: '))

    for i in computer:
        if i != len(computer):
            print('სცადე თავიდან!')
        elif i == len(computer):
            print('გილოცავ!')
            break
        else:
            print('Error')