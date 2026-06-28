#    მომხმარებელს უნდა შეეძლოს:

#    მოთამაშის დამატება
#    მოთამაშეების ნახვა
#    ქულის დამატება მოთამაშისთვის
#    საუკეთესო მოთამაშის ნახვა
#    მოთამაშის წაშლა
#    გამოსვლა

player = []
score = []

def chek():
    if len(player) == 0:
        print('no player')

def add_player():
    name = input('enter player name')
    player.append(name)
    print('player added successfuly')

def view_player():
    chek()
    print('\nplayers: ')
    for i in range(len(player)):
        print(f'{i} - {player[i]} - {score[i]}')

def add_score():
    chek()
    name = input('enter player name: ')
    if name in player:
        index = player.index(name)
        scores = int(input('enter score: '))
        scores[index] += score
        print('score added')
    else:
        print('player not found')

def best():
    best_index = score.index(max(score))
    print(player[best_index], '-', score[best_index], 'goals')

def remove():
    view_player()

    name = int(input('enter index: '))

    if 0 <= name < len(player):
        r = player[name]
        player.remove(r)
        print('player removed successfuly')
    else:
        print('wrong index')

while True:
    print('\n==== game ====')
    print('1. add player')
    print('2. view player')
    print('3. add score')
    print('4. view best player')
    print('5. remove player')
    print('6. exit')

    c = input('choose')

    if c == '1':
        add_player()
    elif c == '2':
        view_player()
    elif c == '3':
        add_score()
    elif c == '4':
        best()
    elif c == '5':
        remove()
    elif c == '6':
        print('goodbye')
        break
    else:
        print('wrong choice')