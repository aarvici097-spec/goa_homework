# 2. მომხმარებელს უნდა შეეძლოს:

# თავისუფალი ადგილების ნახვა
# ადგილის დაჯავშნა
# ჯავშნების ნახვა
# ჯავშნის გაუქმება
# გამოსვლა

free_seat = ['1A', '2A', '3A', '1B', '2B', '3B']
not_free_seats = ['8K', '4B', '4A']
reservation = []

#თავისუფალი ადგილების ნახვა
def view_free_seats():
    print('\nthis is free seats: ')

    for i in range(len(free_seat)):
        print(f'{i + 1} - {free_seat[i]}')
    
    print('\nThis seats is not free: ')

    for y in range(len(not_free_seats)):
        print(f'{y + 1} - {not_free_seats[y]}')

#დაჯავშნა
def reservationn():
    choise = int(input('enter reservation index: '))
    
    if 0 <= choise < len(free_seat):
        add = free_seat[choise]
        reservation.append(add)
        free_seat.remove(add)
        not_free_seats.append(add)

        print('reservation successfuly!')

#ჯავშნის ნახვა
def view_reservation():
    if len(reservation) == 0:
        print('no reservation!')
    else:

        print('\nyour reservation')
        for i in range(len(reservation)):
            print(f'{i} - {reservation[i]}')

#ჯავშნის გაუქმება
def cancel_reservation():
    if len(reservation) == 0:
        print('\nno reservation')

    print('\nyour reservation: ')
    for i in range(len(reservation)):
        print(f'{i} - {reservation[i]}')

    cancel = int(input('enter remove index: '))

    if 0 <= cancel < len(reservation):
        remove = reservation[cancel]
        reservation.remove(remove)
        free_seat.append(cancel)

        print('\nreservation cancelled!')


while True:
    print('\n==== Seat reservation ====')
    print('1. view free seats')
    print('2. reservation')
    print('3. view reservation')
    print('4. cancel reservation')
    print('5. Exit')

    choise = input('choose: ')

    if choise == '1':
        view_free_seats()
    elif choise == '2':
        reservationn()
    elif choise == '3':
        view_reservation()
    elif choise == '4':
        cancel_reservation()
    elif choise == '5':
        print('GoodBye!')
        break
    else:
        print('Wrong choise!')