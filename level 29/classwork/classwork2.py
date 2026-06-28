# 2. მომხარებელს უნდა შეეძლოს: 
#    თავისუფალი ადგილების ნახვა 
#    ადგილის დაჯავშნა
#    ჯავშნების ნახვა
#    ჯავშნის გაუქმება
#    ავტობუსის შევსების პროცენტის ნახვა 
#    გამოსვლა

buss = ['A1', 'A2', 'A3', 'A4', 'A5']
reservation = []

def chek():
    if len(reservation) == 0:
        print('no reservation!')

def view_free_seats():
    print('free seats: ')
    for i in range(len(buss)):
        print(f'{i} - {buss[i]}')

def reserv_view():
    chek()

    print('your reservation: ')
    for i in range(len(reservation)):
        print(f'{i} - {reservation[i]}')

def reserv():
    view_free_seats()

    name = int(input('enter index: '))

    if 0 <= name < len(buss):
        r = buss[name]
        reservation.append(r)
        buss.remove(r)
        print('reserv added')
    else:
        print('wrong index')

def cancel():
    chek()

    name = int(input('enter index: '))

    if 0 <= name < len(buss):
        r = buss[name]
        reservation.remove(r)
        buss.append(r)
        print('reserv canceled')
    else:
        print('wrong index')

def procent():
    chek()

    total = 20
    proce = len(reservation) / total * 100
    print(f'buss fill procent is {proce}%')

while True:
    print('\n==== bus ====')
    print('1. reserv')
    print('2. view free seats')
    print('3. view reservatiob')
    print('4. chek buss fill procent')
    print('5. remove reservation')
    print('6. exit')

    choice = input('choose: ')

    if choice == '1':
        reserv()
    elif choice == '2':
        view_free_seats()
    elif choice == '3':
        reserv_view()
    elif choice == '4':
        procent()
    elif choice == '5':
        cancel()
    elif choice == '6':
        print('goodbye')
        break
    else:
        print('wrong choice!')