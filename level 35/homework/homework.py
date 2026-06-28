# Hotel Reservation System
#    მომხმარებელს უნდა შეეძლოს:
#    ოთახების ნახვა
#    ოთახის დაჯავშნა
#    ჯავშნის გაუქმება
#    ბალანსის ნახვა
#    ბალანსის შევსება
#    ყველაზე ძვირიანი ჯავშნის ნახვა
#    ჯავშნების რაოდენობის ნახვა
#    გადახდილი თანხის ნახვა
#    გამოსვლა
#    Admin Panel
#   ადმინს უნდა შეეძლოს:
#    ოთახის დამატება
#    ოთახის წაშლა
#    ყველა ოთახის ნახვა
#    ყველაზე ძვირიანი ოთახის ნახვა
#    ყველაზე იაფი ოთახის ნახვა
#    სასტუმროს მთლიანი ღირებულების ნახვა
#    დაჯავშნების ისტორიის ნახვა

room = [['A1', 20], ['A2', 30], ['A3', 35], ['B1', 60], ['B2', 70], ['B3', 75]]
reservation = []
history = []
balance = 300

def view_rooms():
    print('\nAvailable rooms: ')
    for i in range(len(room)):
        print(f'{i}. {room[i][0]} | {room[i][1]} - GEL')

def room_reservation():
    global balance
    view_rooms()

    guest = int(input('enter room index: '))

    if 0 <= guest < len(room):
        a = room[guest]
        reservation.append(a)
        history.append(a)
        print('room added!')
        balance -= a[1]

    elif balance < a[1]:
        print('not enough money')
    else:
        print('wrong index!')

def cancel_reservation():
    if len(reservation) == 0:
        print('no reservation!')

    print('\nYour reservations: ')
    for i in range(len(reservation)):
        print(f'{i}. {reservation[i][0]} | {reservation[i][1]} - GEL')

    guest = int(input('enter room index: '))

    if 0 <= guest < len(reservation):
        r = reservation[guest]
        reservation.remove(r)
        print('reservation canceled')
    else:
        print('wrong index')

def view_balance():
    print(f'your balance: {balance} - GEL')

def add_balance():
    global balance
    add_guest = int(input('enter money amount: '))
    balance += add_guest

def expensive():
    up = reservation[0]
    for i in room:
        if i[1] > up[1]:
            up = i

            print(f'most expensive room is {up[0]} | {up[1]} - GEL')

def reservation_len():
    print(len(reservation))

def money():
    total = 0
    for i in room:
        total += i[1]
    
    print(f'reservation money is {total}')

def admin_panel():
    guest = input('enter password: ')

    if guest != '123':
        print('wrong password!')
    else:
        while True:
            print('\n==== ADMIN PANEL ====')
            print('1. add room')
            print('2. remove room')
            print('3. view rooms')
            print('4. most expensive room')
            print('5. most cheapest room')
            print('6. hotel money')
            print('7. view history')
            print('8. exit')

            choice = input('choose: ')

            if choice == '1':
                add_name = input('enter room name: ')
                add_price = int(input('enter room price: '))

                room.append([add_name, add_price])
                print('room added!')

            elif choice == '2':
                print('\nrooms: ')
                for i in range(len(room)):
                    print(f'{i}. {room[i][0]} | {room[i][1]} - GEL')

                guest = int(input('enter room index: '))

                if 0 <= guest < len(room):
                    r = room[guest]
                    room.remove(r)
                    print('room removed')
                else:
                    print('wrong index')

            elif choice == '3':
                view_rooms()
            
            elif choice == '4':
                up = room[0]
                for i in room:
                    if i[1] > up[1]:
                        up = i
                        print(f'{up} is most expensive room')
            
            elif choice == '5':
                less = room[0]
                for i in room:
                    if i[1] < less[1]:
                        less = i
                        print(f'most cheapest room is {less} - GEL')
            
            elif choice == '6':
                total = 0
                for i in room:
                    total += i[1]
                print(f'total is: {total} GEL')
                
            elif choice == '7':
                print('reservation history: ')
                for i in range(len(history)):
                    print(f'{i}. {history[i][0]}')

            elif choice == '8':
                print('GoodBye!')
                break

while True:
    print('\n==== HOTEL ====')
    print('1. view rooms')
    print('2. reserve room')
    print('3. cancel reservation')
    print('4. view balance')
    print('5. add balance')
    print('6. most expensive room')
    print('7. reservation len')
    print('8. reservation money')
    print('9. admin panel')
    print('10. exit')

    choice = input('choose: ')

    if choice == '1':
        view_rooms()
    elif choice == '2':
        room_reservation()
    elif choice == '3':
        cancel_reservation()
    elif choice == '4':
        view_balance()
    elif choice == '5':
        add_balance()
    elif choice == '6':
        expensive()
    elif choice == '7':
        reservation_len()
    elif choice == '8':
        reservation_len()
    elif choice == '9':
        admin_panel()
    elif choice == '10':
        print('goodbye')
        break
    else:
        print('wrong choice!')