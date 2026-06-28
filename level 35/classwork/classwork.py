# tech store system
#  მომხმარებელს უნდა შეეძლოს: 
#    1. პროდუქტების ნახვა
#    2. პროდუქტის ყიდვა
#    3. კალასთის ნახვა
#    4. კალათიდან წაშლა
#    5. ბალანსის ნახვა
#    6. ბალანსის შევსება
#    7. შეყიდვების ისტორიის ნახვა
#    8. ყველაზე ძვირიანი ნაყიდი პროდუქტის ნახვა
#    9. კალათის ჯამური ღირებულების ნახვა
#  ადმინს უნდა შეეძლოს:
#    1. პროდუქტის დამატება
#    2. პროდუქტის წაშლა
#    3. ყველა პროდუქტის ნახვა
#    4. მაღაზიის მთლიანი ღირებულების ნახვა
#    5. ყველაზე ძვირიანი პროდუქტის ნახვა
#    6. ყველაზე იაფი პროდუქტის ნახვა


products = [['laptop', 2500], ['monitor', 300], ['mouse', 120], ['pc', 5000], ['keyboard', 200]]
cart = []
history = []
balance = 7000


def show_product():
    print('\nProducts: ')
    for i in range(len(products)):
        print(f'{i + 1}. {products[i][0]} | {products[i][1]} - $')

def buy_product():
    global balance

    name = input("Enter product name: ")

    for i in products:
        if i[0].lower() == name.lower():

            if balance >= i[1]:
                balance -= i[1]
                cart.append(i)
                history.append(i)
                print("Product purchased!")
            else:
                print("Not enough balance!")

            return

    print("Product not found!")



def view_cart():
    print('\nyour cart:')

    for i in range(len(cart)):
        print(f'{i + 1}. {cart[i][0]} | {cart[i][1]} - $')

def remove_cart():
    view_cart()

    remove_guest = int(input('enter index to remove: '))

    if 1 <= remove_guest < len(cart):
        r = cart[remove_guest]
        cart.remove(r)
        print('product removed successfuly!')
    else:
        print('wrong index!')

def view_balance():
    print('\nYour balance:', balance, '-', '$')

def balance_add():
    global balance
    add = int(input('add balance: '))
    balance += add
    print('money added!')

def view_history():
    print('\nyour history: ', history)

def most_expensive():
    if len(history) == 0:
        print('\nno history!')
        return
    expensive = history[0]
    for i in history:
        if i[1] > expensive[1]:
            expensive = i
            print(f'most expensive product was {expensive}')

def cart_sum():
    total = 0
    for i in cart:
        total += i[1]
    print(total)

def admin_panel():
    guest = input('enter password: ')
    if guest != '123':
        print('wrong password!')
    else:
        while True:
            print('\n==== admin pannel ====')
            print('1. add product')
            print('2. remove product')
            print('3. show products')
            print('4. product total')
            print('5. view most expensive thing')
            print('6. view most cheapest thing')
            print('7. exit')

            choice = input('choose: ')
            
            if choice == '1':
                admin_add = input('enter product name: ')
                admin_add_price = int(input('enter product price: '))

                products.append([admin_add, admin_add_price])
                print('product added')

            elif choice == '2':
                show_product()

                remove_guest = int(input('enter index to remove: '))

                if 1 <= remove_guest < len(products):
                    r = products[remove_guest]
                    products.remove(r)
                    print('product removed successfuly!')
                else:
                    print('wrong index!')
                
            elif choice == '3':
                show_product()
            
            elif choice == '4':
                total = 0
                for i in products:
                    total += i[1]
                
                print(f'product total is {total} - GEL')

            elif choice == '5':
                up = 0
                for i in products:
                    if products[1] > up:
                        up = i
                        print(f'{up} is most expensive product')
            
            elif choice == '6':
                less = None
                for i in products:
                    if products[1] < less:
                        less = i
                        print(f'most cheapest product is {less} - GEL')
            
            elif choice == '7':
                print('GoodBye!')
                break


while True:
    print('\n==== shop ====')
    print('1. add product')
    print('2. buy product')
    print('3. view cart')
    print('4. remove cart')
    print('5. view balance')
    print('6. balance add')
    print('7. view history')
    print('8. most expensive product')
    print('9. cart sum')
    print('10. admin panel')

    choice = input('choose: ')

    if choice == '1':
        show_product()
    elif choice == '2':
        buy_product()
    elif choice == '3':
        view_cart()
    elif choice == '4':
        remove_cart()
    elif choice == '5':
        view_balance()
    elif choice == '6':
        balance_add()
    elif choice == '7':
        view_history()
    elif choice == '8':
        most_expensive()
    elif choice == '9':
        cart_sum()
    elif choice == '10':
        admin_panel()
    else:
        print('wrong choice')