# 1. მომხმარებელს უნდა შეეძლოს:

#    პროდუქტის დამატება კალათაში
#    კალათის ნახვა
#    პროდუქტის წაშლა
#    პროდუქტის რაოდენობის შეცვლა
#    ჯამური ფასის გამოთვლა
#    ყველაზე ძვირიანი პროდუქტის ნახვა
#    კალათის გასუფთავება
#    გამოსვლა

# 2. მომხმარებელს უნდა შეეძლოს:

product = []
cart = []

def add_product():
    add_guest = input('enter product: ')
    add_guest2 = int(input('enter quantity: '))
    add_guest3 = int(input('enter price: '))
    product.append([add_guest, add_guest3, add_guest2])
    print('product added successfuly!')

def view_product():
    print('product: ')
    for i in range(len(cart)):
        print(f'{i}. {cart[i]}')

def remove_product():
    if len(cart) == 0:
        print('cart is empty!')

    view_product()

    guest_remove = int(input('enter index to remove: '))

    if 0 <= guest_remove < len(cart):
        r = cart[guest_remove]
        cart.remove(r)
        print('product removed')
    else:
        print('wrong index')

def cahnge_quantity():
    view_product()
    if len(cart) == 0:
        print('cart is empty!')

    else:
        guest = int(input('enter index: '))

        if 0 <= guest < len(cart):

            guest_change = int(input('enter number to change: '))

            for i in cart:
                i[1] = guest_change
                print('quantity changed')
                print(cart)
        else:
            print('wrong index')

def sum_cart():
    total = 0
    for i in cart:
        total += i[1]
    print(total)

def expensive():
    up = 0
    for i in product:
        if product[1] > up:
            up = i
    print(f'{up} is most expensive product')


while True:
    print('\n==== shop ====')
    print('1. add product')
    print('2. view cart')
    print('3. remove product')
    print('4. change quantity')
    print('5. cart sum')
    print('6. most expensive product')
    print('7. exit')

    choice = input('choose: ')

    if choice == '1':
        add_product()
    elif choice == '2':
        view_product()
    elif choice == '3':
        remove_product()
    elif choice == '4':
        cahnge_quantity()
    elif choice == '5':
        sum_cart()
    elif choice == '6':
        expensive()
    elif choice == '7':
        print('goodbye')
        break
    else:
        print('wrong choice')