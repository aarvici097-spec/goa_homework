# 4. მომხმარებელს უნდა შეეძლოს:
#    თავისუფალი ადგილების ნახვა
#    ფრენის დაჯავშნა
#    ჯავშნების ნახვა
#    ჯავშნის გაუქმება
#    გამოსვლა

fly = ['1A' , '2A', '3A', '4A']
reservation = []

def view_fly():
    print('free seats: ')
    for i in range(len(fly)):
        print(f'{i} - {fly[i]}')

def reserv():
    print('\nreservation')

    for i in range(len(fly)):
        print(f'{i} - {fly[i]}')
    res = int(input('enter index: '))

    if 0 <= res < len(fly):
        r = fly[res]
        reservation.append(r)
        print('reservation added')
    else:
        print('wrong index!')

def view_reservation():
    if len(reservation) == 0:
        print('you dont have reservation!')

    print('your reservations: ')
    for i in range(len(reservation)):
        print(f'{i} - {reservation[i]}')

def remove_reservation():
    if len(reservation) == 0:
        print('you dont have reservation!')

    print('your reservations: ')
    for i in range(len(reservation)):
        print(f'{i} - {reservation[i]}')

    remove = int(input('enter index tp remove: '))

    if 0 <= remove < len(reservation):
        r = reservation[remove]
        reservation.remove(r)
        print('reservation canceled')

while True:
    print('\n==== fly ====')
    print('1. view seats')
    print('2. add reservation')
    print('3. view reservation')
    print('4. cancel reservation')
    print('5. Exit')

    choice = input('choose: ')

    if choice == '1':
        view_fly()
    elif choice == '2':
        reserv()
    elif choice == '3':
        view_reservation()
    elif choice == '4':
        remove_reservation()
    elif choice == '5':
        print('goodbye!')
        break
    else:
        print('wrong choice')