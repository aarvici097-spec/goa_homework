# ფუნქციები
# ტელეფონის დამატება
# Model
# Brand
# RAM
# Price
# Status (In Stock)
# ყველა ტელეფონის ნახვა
# ტელეფონის წაშლა
# ტელეფონის გაყიდვა
# Status → Sold
# ყველაზე ძვირიანი ტელეფონი
# ყველაზე მეტი RAM-ის მქონე ტელეფონი
# მაღაზიის საერთო ღირებულება
# გამოსვლა

shop = []

def add_phone():
    print('\nadd phone: ')
    model = input('enter phone model: ')
    brand = input('enter phone brand: ')
    ram = int(input('enter phone RAM: '))
    price = int(input('enter phone price: '))

    shop.append([model, brand, ram, price, 'In Stock'])

    print('phone added successfuly!')

def view_all_phone():
    if len(shop) == 0:
        print('shop is empty!')
    else:
        for i in shop:
            print('phone model - ', i[0])
            print('phone brand - ', i[1])
            print('phone ram - ', i[2])
            print('phone price - ', i[3])
            print('phone status - ', i[4])

def remove_phone():
    if len(shop) == 0:
        print('shop is empty!')
    else:
        remove = input('enter phone model: ')

        for i in shop:
            if i[0].lower() == remove.lower():
                shop.remove(remove)
                print('phone removed successfuly!')
            else:
                print('phone not found!')

def sell_phone():
    if len(shop) == 0:
        print('shop is empty!')
    else:
        sell = input('enter phone model: ')

        for i in shop:
            if i[0].lower() == sell.lower():
                i[4] = 'sold'
                return
            else:
                print('phone not found!')

def exp_phone():
    if len(shop) == 0:
        print('shop is empty!')
    else:
        exp = shop[0]

        for i in shop:
            if i[3] > exp[3]:
                exp = i

                print('phone model - ', exp[0])
                print('phone price - ', exp[4])

def strongest_phone():
    if len(shop) == 0:
        print('shop is empty!')
    else:
        strongest = shop[0]

        for i in shop:
            if i[3] > strongest[3]:
                strongest = i

                print('phone model - ', strongest[0])
                print('phone RAM - ', strongest[2])

def shop_price():
    total = 0
    for i in shop:
        total += i[3]
    print(f'shop total is {total} GEL')

while True:
    print('\n==== SHOP ====')
    print('1. add phone')
    print('2. view all phone')
    print('3. remove phone')
    print('4. sell phone')
    print('5. view most expensive phone')
    print('6. view most strongest phone')
    print('7. view shop price')
    print('8. exit')

    choice = input('choose: ')

    if choice == '1':
        add_phone()
    elif choice == '2':
        view_all_phone()
    elif choice == '3':
        remove_phone()
    elif choice == '4':
        sell_phone()
    elif choice == '5':
        exp_phone()
    elif choice == '6':
        strongest_phone()
    elif choice == '7':
        shop_price()
    elif choice == '8':
        print('goodbye')
        break
    else:
        print('wrong choice')