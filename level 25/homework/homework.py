# 2. Online Shop System

#    შექმენი ონლაინ მაღაზიის სისტემა.

#    მომხმარებელს უნდა შეეძლოს:
#    პროდუქტების ნახვა
#    კალათაში დამატება
#    კალათის ნახვა
#    კალათიდან წაშლა
#    გადახდა
#    ბალანსის ნახვა
#    შენაძენების ისტორიის ნახვა
#    Admin Panel
#    გამოსვლა


products = [['mouse', 60], ['keyboard', 180], ['monitor', 500], ['laptop', 2500]]
cart = []
history = []
balance = 5000

# === პროდუქტის ნახვა
def view_product():
    print('\nProducts: ')

    for i in range(len(products)):
        product_name = products[i][0]
        product_price = products[i][1]

        print(f'{i + 1}. {product_name} - {product_price} GEL')

# === პროდუქტის დამატება
def add_product():

    view_product()

    choice = int(input("Choose product number: "))

    if 1 <= choice <= len(products):

        cart.append(choice - 1)

        print("Product added!")

    else:

        print("Invalid choice!")

# === კალათას ნახვა
def view_cart():
    if len(cart) == 0:
        print('\nCart Is Empty!')
    
        total = 0

    print("\n--- Cart ---")
    for item in cart:
        print(products[item][0], "-", products[item][1], "GEL")
        total += products[item][1]

    print("Total:", total, "GEL")

# === კალათიდან ამოღება
def remove_cart():
    if len(cart) == 0:
        print('\nCart Is Empty!')
    
    else:
        for i in range(len(cart)):
            cart_name = cart[i][0]
            cart_price = cart[i][1]

            print(f'{i + 1}. {cart_name} - {cart_price} GEL')

        remove_index = int(input('enter index to remove product: '))

        if remove_index > 0 and remove_index < len(cart):
            product = products[remove_index]
            cart_name = cart[i][0]
            cart_price = cart[i][1]

            cart.pop(remove_index)

            print('\nProduct Removed Successfuly!')
        else:
            print('Invalid Index!')

# === შეძენა
def purchase():
    if len(cart) == 0:
        print('\nCart Is Empty!')
    else:
        print('Product Is Purchased Successfuly!')
        cart.clear()

# === ბალანსის ნახვა
def balancee():
    print('\nYour Balance: ')
    print(f'{balance} - GEL')

# === კალათას ისტორიის ნახვა
def cart_history():
    if len(history) == 0:
        print('\nNo Cart History!')
    
    else:
        print('\nYour Cart History: ')

        for historys in history:
            print(historys)

# === ადმინ პანელი
def admin_panel():
    admin_name = 'Admin'
    admin_password = 'wow123'
    i = 0

    admin_guest = input('Enter Your Name: ')
    
    if admin_guest == admin_name:

        if admin_guest != admin_name:
            print('Wrong Name!')

        print('You Have 3 Try!')
        while i < 3:
            password = input('\nEnter Password: ')

            if password != admin_password:
                print('Wrong password!')
            i += 1
        
        if password == admin_password:
            while True:
                print('\n====Admin Panel====')
                print('1. Add Product')
                print('2. Remove Product')
                print('3. View Products')

                choise = input('choose: ')

                if choise == '1':
                    add_products = input('Enter Product Name: ')
                    add_price = int(input('Enter Product Price: '))

                    products.append([add_products, add_price])

                    print('Product Added Successfuly!')

                elif choise == '2':
                    for i in range(len(products)):
                        product_name = products[i][0]
                        product_price = products[i][1]

                        print(f'{i + 1}. {product_name} - {product_price} GEL')

                        remove_index = int(input('Enter Index To Remove: '))

                        if remove_index > 0 and remove_index < len(products):
                            index = products.remove(remove_index)

                            print('Product Removed Successfuly!')
                        
                        else:
                            print('Wrong Index!')
                
                elif choise == '3':
                    print('\nProducts: ')

                    for product in products:
                        print(product)


# ოლაინ მაღაზია
while True:
    print('\n====Online Shop====')
    print('1. View Products')
    print('2. Add Product')
    print('3. View Cart')
    print('4. Remove Product')
    print('5. Buy')
    print('6. View Balance')
    print('7. View History')
    print('8. Admin Panel')
    print('9. Exit')

    choise = input('Choose: ')

    if choise == '1':
        view_product()

    elif choise == '2':
        add_product()

    elif choise == '3':
        view_cart()

    elif choise == '4':
        remove_cart()

    elif choise == '5':
        purchase()

    elif choise == '6':
        balancee()

    elif choise == '7':
        cart_history()
    
    elif choise == '8':
        admin_panel()
    
    elif choise == '9':
        print('GoodBye!')
        break