# 5. "სასტუმროს დაჯავშნის სისტემა"

# რომელშიც გააერთიანებს:

# სიები
# ციკლები
# პირობითები
# ბალანსი
# ჯავშნები
# ისტორია
# Admin Panel

username = input('enter your name: ')

password = 'admin123'
rooms = [
    ['single room', 170],
    ['big room', 230],
    ['luxary room', 400]
]

balance = 1200

reservation = []
history = []
discount = 0

while True:
    print('\n---MENU---')
    print('1. view room')
    print('2. book room')
    print('3. reservation')
    print('4. history')
    print('5. exit')
    
    choose = input('choose : ')

    if choose == '1':
        print('\nAvailable rooms: ')

        for i in range(len(rooms)):
            room_name = rooms[i][0]
            room_price = rooms[i][1]

            print(f'{i}. {room_name} - {room_price} GEL')

    elif choose == '2':

        for i in range(len(rooms)):
            room_name = rooms[i][0]
            room_price = rooms[i][1]

            print(f'{i}. {room_name} - {room_price} GEL')

        index = int(input("Enter room index: "))

        if 0 <= index < len(rooms):

            room = rooms[index]
            price = room[1]

            if discount > 0:
                price = price - (price * discount / 100)

            reservation.append([room[0], price])
            history.append([room[0],])

            print("Booked successfully!")

        else:
            print("Invalid room index")

    elif choose == '3':

        if len(reservation) == 0:
            print('no reservation!')
        
        else:
            print('\nYour Reservation: ')

            for room in reservation:
                print(room)

    elif choose == '4':
        if len(history) == 0:
            print('\nNO booking history!')

        else:
            print('Your booking history: ')

            for room in history:
                print(room)
    
    elif choose == '5':
        print('GoodBye!')
        break

    elif choose == "6":

        admin = input("Admin username: ")
        admin_pin = input("Admin PIN: ")

        if admin == "admin" and admin_pin == "admin123":

            while True:

                print("\n===== ADMIN PANEL =====")
                print("1. Add Room")
                print("2. Delete Room")
                print("3. View Rooms")
                print("4. Exit Admin")

                a = input("Choose: ")

                # ADD ROOM
                if a == "1":

                    name = input("Room name: ")
                    price = int(input("Price: "))

                    rooms.append([name, price])

                    print("Room added!")

                # DELETE ROOM
                elif a == "2":

                    name = input("Room name to delete: ")

                    found = False

                    for r in rooms:
                        if r[0] == name:
                            rooms.remove(r)
                            found = True
                            print("Room deleted!")
                            break

                    if not found:
                        print("Room not found!")


                # VIEW ROOMS
                elif a == "3":
                    for r in range(len(rooms)):
                        print(rooms[r], "-", price[r], "$")

                # EXIT ADMIN
                elif a == "4":
                    break

                else:
                    print("Wrong option!")

        else:
            print("Wrong admin credentials!")