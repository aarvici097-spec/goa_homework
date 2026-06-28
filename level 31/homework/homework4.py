# 4. მომხმარებელს უნდა შეეძლოს:
#    გუნდის დამატება
#    გუნდების ნახვა
#    ქულების დამატება გუნდისთვის
#    ლიდერი გუნდის ნახვა
#    გუნდის წაშლა
#    გამოსვლა

teams = []
points = []

def add_team():
    name = input('enter team name: ')
    teams.append(name)
    points.append(0)

def view_teams():
    if len(teams) == 0:
        print('no teams!')
    else:
        for i in range(len(teams)):
            print(f'{i} - {teams[i]} - points: {points[i]}')

def add_points():
    view_teams()

    index = int(input('enter team index: '))

    if 0 <= index < len(teams):
        score = int(input('enter points: '))
        points[index] += score

def leader_team():
    if len(teams) == 0:
        print('no teams!')
    else:
        best = max(points)
        index = points.index(best)
        print(teams[index], '-', best)

def delete_team():
    view_teams()

    index = int(input('enter index: '))

    if 0 <= index < len(teams):
        teams.pop(index)
        points.pop(index)

while True:
    print('\n==== teams ====')
    print('1.add team')
    print('2.view teams')
    print('3.add points')
    print('4.leader team')
    print('5.delete team')
    print('6.exit')

    choice = input('choose: ')

    if choice == '1':
        add_team()
    elif choice == '2':
        view_teams()
    elif choice == '3':
        add_points()
    elif choice == '4':
        leader_team()
    elif choice == '5':
        delete_team()
    elif choice == '6':
        print('goodbye')
        break
    else:
        print('wrong choice!')