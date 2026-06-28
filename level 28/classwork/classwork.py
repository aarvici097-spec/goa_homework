# 1. მომხმარებელს უნდა შეეძლოს:

#    პროდუქტის დამატება კალათაში
#    კალათის ნახვა
#    პროდუქტის წაშლა
#    კალათის გასუფთავება
#    გამოსვლა

cart = []
def chek():
    if len(cart) == 0:
        print('\ncart is empty!')

def view_cart():
    chek()

    print('\nyour cart: ')
    for carts in cart:
        print(carts)

def add_product():
    product_name = input('enter product')
    cart.append(product_name)
    print('product added!')

def remove_product():
    chek()

    for i in range(len(cart)):
        print(f'{i} - {cart[i]}')
    
    choice = int(input('enter product index to remove: '))

    if 1 <= choice < len(cart):
        remove = cart[choice]
        cart.remove(remove)

        print('product removed successfuly!')
    else:
        print('wrong index!')

def clear_cart():
    chek()

    guest = input('do you want to clear your cart? (yes or no): ')

    if guest == 'yes':
        cart.clear()
        print('cart cleared successfuly!')
    elif guest == 'no':
        print('')
    else:
        print('wrong choise')

while True:
    print('\n==== products ====')
    print('1. view cart')
    print('2. add product')
    print('3. remove product')
    print('4. clear cart')
    print('5. Exit')

    choice = input('choose: ')

    if choice == '1':
        view_cart()
    elif choice == '2':
        add_product()
    elif choice == '3':
        remove_product()
    elif choice == '4':
        clear_cart()
    elif choice == '5':
        print('Goodbyee')
        break
    else:
        ('wrong choice!')