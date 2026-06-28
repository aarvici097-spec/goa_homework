username = input("Enter username: ")

balance = 1200

vip = False

vip_question = input("Are you VIP? (yes/no): ")

if vip_question == "yes":
    vip = True

rooms = [["Single Room", 100], ["Double Room", 200], ["VIP Room", 500]]

reservations = []
history = []

while True:
    print("\n--- HOTEL SYSTEM ---")
    print("1. View Rooms")
    print("2. Book Room")
    print("3. View Reservations")
    print("4. Cancel Reservation")
    print("5. Payment")
    print("6. Balance")
    print("7. Booking History")
    print("8. Exit")

    #admin
    if username == "admin":
        print("9. Add Room")
        print("10. Remove Room")

    choose = input('choose: ')
    #rooms
    if choose == '1':
        print('\nAvailable rooms: ')

        for i in range(len(rooms)):
            room_name = rooms[i][0]
            room_price = rooms[i][1]

            if vip:
                room_price = room_price * 0.8

            print(f'{i}. {room_name} - {room_price} GEL')
    
    #book rooms
    elif choose == '2':

        print('\nRooms: ')

        for i in range(len(rooms)):
            room_name = rooms[i][0]
            room_price = rooms[i][1]
        
            if vip:
                room_price = room_price * 0.8

            print(f'{i}. {room_name} - {room_price} GEL')

        room_index = int(input('enter room index: '))

        if room_index >= 0 and room_index < len(rooms):
            room = rooms[room_index]
            room_name = room[0]
            room_price = room[1]

            if vip:
                room_price = room_price * 0.8

            if balance >= room_price:
                reservations.append(room_name)
                history.append(room_name)

                balance -= room_price

                print('room booked!')
            else:
                print('not enough money!')
        else:
            print('invalid room!')
            
    elif choose == '3':
        
        if len(reservations) == 0:
            print('no reservation')
        
        else:
            print('\nYour resrvation: ')

            for room in reservations:
                print(room)

    elif choose == '4':

        if len(reservations) == 0:
            print('no reservation!')
        
        else:
            print('\nYour reservations: ')
            
            for i in range(len(reservations)):
                print(f'{i}. {reservations[i]}')

            remove_index = int(input('choose reservation index: '))

            if remove_index >= 0 and remove_index < len(reservations):
                remove_index = reservations.pop(remove_index)

                print(f'{remove_index} canceled')
            
            else:
                print('invalid index')

    elif choose == '5':

        if len(reservations) == 0:
            print('no reservation!')

        else:
            print('payment successful')
            reservations.clear()

    elif choose == '6':
        print(f'Balance: {balance} GEL')
    
    elif choose == '7':
        if len(history) == 0:
            print('no booking history!')
        else:
            print('\nBooking history: ')

            for room in history:
                print(room)

    elif choose == '8':
        print('Goodbye!')
        break

    elif choose == '9' and username == 'admin':
        
        room_name = input('enter room name: ')
        room_price = int(input('enter room price: '))

        rooms.append([room_name, room_price])

        print('added successfuly!')

    
    elif choose == '10' and username == 'admin':

        print('\nRooms: ')

        for i in range(len(rooms)):
            print(f'{i}. {rooms[i][0]} - {rooms[i][1]} GEL')

        remove_rooms = int(input('ender index to remove: '))

        if remove_rooms >= 0 and remove_rooms < len(rooms):

            delete = rooms.pop(remove_rooms)

            print('room deleted!')
        else:
            print('invalid index')
    else:
        print('invalid choice')