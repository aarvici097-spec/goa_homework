
# 1. მომხმარებელს უნდა შეეძლოს:

#    ფეხბურთელის დამატება
#    ფეხბურთელების ნახვა
#    გოლის დამატება ფეხბურთელისთვის
#    საუკეთესო ბომბარდირის ნახვა
#    ფეხბურთელის წაშლა
#    გამოსვლა

football = []
goals = []
best = []

def chek():
    if len(football) == 0:
        print('emptry!')

def view_footballers():
    chek()

    print('\nfootballers: ')
    for i in range(len(football)):
        print(f'{i} - {football[i]}')

def add_footballers():
    name = input('enter footballer name: ')
    football.append(name)
    print('footballer added successfuly!')

def add_goal():
    name = input('enter footballer name: ')
    if name in football:
        goal = int(input('enter goal: '))
        goals.append(goal)
        print('goal added successfuly!')
    else:
        print('footballer not found')

def bestt():
    chek()

    best_index = goals.index(max(goals))
    print(football[best_index], '-', goals[best_index], 'goals')

def remove_player():
    view_footballers()

    name = int(input('enter index of player to remove: '))

    if 0 <= name < len(football):
        r = football[name]
        football.remove(r)
        print('player removed successfuly!')
    else:
        print('wrong index!')

while True:
    print('\n==== football ====')
    print('1. add player')
    print('2. view player')
    print('3. view best player')
    print('4. add goal to player')
    print('5. remove player')
    print('6. exit')

    c = input('choose: ')

    if c == '1':
        add_footballers()
    elif c == '2':
        view_footballers()
    elif c == '3':
        bestt()
    elif c == '4':
        add_goal()
    elif c == '5':
        remove_player()
    elif c == '6':
        print('goodbye')
        break
    else:
        print('wrong choice')