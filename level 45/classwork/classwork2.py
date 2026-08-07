
# შექმენი პითონ პროგრამა, სადაც მომხმარებელს შეეძლება:
#  1 - ატრაქციონის დამატება
#  2 - ყველა ატრაქციონის ნახვა
#  3 - ბალანსის შევსება
#  4 - ბალანსის ნახვა 
#  5 - ატრაქციონის ბილეთის ყიდვა
#  6 - ატრაქციონის წაშლა
#  7 - ყველაზე ძვირიანი ატრაქციონის ნახვა
#  8 - ყველაზე იაფი ატრაქციონის ნახვა
#  9 - გაყიდული ბილეთების რაოდენობის ნახვა
#  10 - მთლიანი შემოსავლის ნახვა
#  11 - გამოსვლა

#   თითოეული ატრაქციონი უნდა ინახავდეს: 
#   list = [name, price, available_tickets, sold_tickets]

atraction = []
balance = 0

def add_atraction():
    name = input('enter name: ')
    price = int(input('enter price: '))
    ticket = int(input('enter available ticket: '))
    
    atraction.append([name,price,ticket,0])
    print('atraction added successfuly!')

def view_atraction():
    if len(atraction) == 0:
        print('no atraction!')
        return
    print('\natractions: ')
    for i in range(len(atraction)):
        print(f'{i}. {atraction[i][0]} - {atraction[i][1]} GEL | available seats - {atraction[i][2]} sold ticket - {atraction[i][3]}')

def refil_balance():
    global balance
    b = int(input('enter money amount: '))
    balance += b
    print('balance added successfuly!')

def view_balance():
    print(f'your balance is {balance} GEL')

def buy_ticket(): 
    global balance 
    guest = input("Attraction name: ") 
    for i in atraction:
        if i[0].lower() == guest.lower(): 
            if i[2] <= 0: print("No tickets available.")
            return 
        if balance < i[1]:
            print("Not enough balance.")
            print("Ticket price:", i[1], "GEL")
            print("Your balance:", balance, "GEL")
            return
            balance -= i[1] 
            i[2] -= 1
            i[3] += 1
            print("Ticket purchased!")
            print("Paid:", i[1], "GEL")
            print("Remaining balance:", balance, "GEL")
            return
            print("Attraction not found.")

def remove_atraction():
    view_atraction()

    remove = int(input('enter index: '))

    if 0 <= remove < len(atraction):
        r = atraction[remove]
        atraction.remove(r)
        print('atraction removed successfuly!')
    else:
        print('wrong index!')

def exp_atraction():
    exp = atraction[0]
    for i in atraction:
        if i[1] > exp[1]:
            exp = i
    print(exp)

def cheap():
    chp = atraction[0]
    for i in atraction:
        if i[1] < chp[1]:
            chp = i
    print(chp)

def sold_ticket():
    total = 0

    for i in atraction:
        total += i[3]
    print('sold ticket - ', total)

def income():
    total = 0

    for i in atraction:
        total += i[1] * i[3]
    
    print('total income is ', total)

while True:
    print('\n==== ATRACTION ====')
    print('1. add atraction')
    print('2. show atractions')
    print('3. fill balance')
    print('4. show balance')
    print('5. buy ticket')
    print('6. remove atraction')
    print('7. view expensive atraction')
    print('8. view cheap atraction')
    print('9. view sold ticket')
    print('10. view income')
    print('11. Exit')

    choice = input('choose: ')

    if choice == '1':
        add_atraction()
    elif choice == '2':
        view_atraction()
    elif choice == '3':
        refil_balance()
    elif choice == '4':
        view_balance()
    elif choice == '5':
        buy_ticket()
    elif choice == '6':
        remove_atraction()
    elif choice == '7':
        exp_atraction()
    elif choice == '8':
        cheap()
    elif choice == '9':
        sold_ticket()
    elif choice == '10':
        income()
    elif choice == '11':
        print('Goodbye!')
        break
    else:
        print('wrong choice!')