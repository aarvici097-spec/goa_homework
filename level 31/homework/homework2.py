# 2. მომხმარებელს უნდა შეეძლოს:

#    მრბოლელის დამატება
#    მრბოლელების ნახვა
#    ქულების დამატება მრბოლელისთვის
#    ჩემპიონატის ლიდერის ნახვა
#    მრბოლელის წაშლა
#    გამოსვლა

racers = []
points = []

def add_racer():
    name = input('enter racer name: ')
    racers.append(name)
    points.append(0)

def view_racers():
    if len(racers) == 0:
        print('no racers!')
    else:
        for i in range(len(racers)):
            print(f'{i} - {racers[i]} - points: {points[i]}')

def add_points():
    view_racers()

    index = int(input('enter racer index: '))

    if 0 <= index < len(racers):
        point = int(input('enter points: '))
        points[index] += point

def leader():
    if len(racers) == 0:
        print('no racers!')
    else:
        best = max(points)
        index = points.index(best)
        print(racers[index], '-', best)

def delete_racer():
    view_racers()

    index = int(input('enter index: '))

    if 0 <= index < len(racers):
        racers.remove(index)
        points.remove(index)

while True:
    print('\n==== racer ====')
    print('1.add racer')
    print('2.view racers')
    print('3.add points')
    print('4.leader')
    print('5.delete racer')
    print('6.exit')

    choice = input('choose: ')

    if choice == '1':
        add_racer()
    elif choice == '2':
        view_racers()
    elif choice == '3':
        add_points()
    elif choice == '4':
        leader()
    elif choice == '5':
        delete_racer()
    elif choice == '6':
        print('goodbey')
        break
    else:
        print('wrong choice!')