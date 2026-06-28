#  computer store
#   1. ტექნიკის ნახვა
#   2. ტექნიკის ყიდვა
#   3. კალათის ნახვა
#   4. პროდუქტის წაშლა კალათიდან
#   5. ბალანსის ნახვა
#   6. ბალანსის შევსება
#   7. ყველაზე ძვირიანი ნაყიდი პროდუქტის ნახვა
#   8. ნაყიდი პროდუქტების რაოდენობის ნახვვა
#   9. გადახდილი თანხის ნახვა
#   10. გამოსვლა

#  admin panel

#   1. ტექნიკის დამატება
#   2. ტექნიკის წაშლა
#   3. ყველა ტექნიკის ნახვა
#   4. ყველაზე ძვირიანი ტექნიკის ნახვა
#   5. ყველაზე იაფი ტექნიკის ნახვა
#   6. მაღაზიის მთლიანი ღირებულების ნახვა
#   7. გაყიდვების ისტორიის ნახვა
#   8. გაყიდული პროდუქტების რაოდენობის ნახვა


tech = [['laptop', 2500], ['mouse', 180], ['mousepad', 60], ['monitor', 300], ['headphone', 200]]
cart = []
sale_history = []
purch_money = 0
purch = 0
balance = 3500

while True:
    print('\n==== TECH SHOP ====')
    print('1. view product')
    print('2. add product')
    print('3. buy product')
    print('4. view cart')
    print('5. remove product')
    print('6. view balance')
    print('7. fill balance')
    print('8. view most expensive product')
    print('9. view purchased product len')
    print('10. view spend money')
    print('11. Admin panel')
    print('12. Exit')

    choice = input('choose: ')

                                    # პროდუქტის ნახვა
    if choice == '1':
        print('\nproducts: ')
        for i in range(len(tech)):
            print(f'{i + 1}. {tech[i][0]} | {tech[i][1]} - GEL')
    
                                    # კალათაში დამატება
    elif choice == '2':
        print('\nproducts: ')
        for i in range(len(tech)):
            print(f'{i}. {tech[i][0]} | {tech[i][1]} - GEL')
        
        buy_guest = int(input('enter product index: '))

        if 0 <= buy_guest < len(tech):
            b = tech[buy_guest]
            cart.append(b)
            print('product added successfuly')
        else:
            print('wrong index!')
    
                                    # პროდუქტის ყიდვა
    elif choice == '3':
        for i in cart:
            if i[1] > balance:
                print('not enough money')
            else:
                print('product purchased successfuly!')
                cart.clear()
                sale_history.append(cart)
                balance -= i[1]
                purch += 1
                purch_money += i[1]

                                    # კალათის ნახვა
    elif choice == '4':
        print('\nyour cart: ')
        for i in range(len(cart)):
            print(f'{i + 1}. {cart[i][0]} | {cart[i][1]} - GEL')
    
                                    # პროდუქტის წაშლა
    elif choice == '5':
        print('\nyour cart: ')
        for i in range(len(cart)):
            print(f'{i}. {cart[i][0]} | {cart[i][1]} - GEL')

        remove_guset = int(input('enter product index: '))

        if 0 <= remove_guset < len(cart):
            r = cart[remove_guset]
            cart.remove(r)
            print('product removed successfuly!')
        else:
            print('wrong index!')

                                    # ბალანსის ნახვა
    elif choice == '6':
        print(f'your balance - {balance} GEL')

                                    # ბალანსის შევსება
    elif choice == '7':
        fill = int(input('enter money amount: '))
        balance += fill
        print('balance filled successfuly!')

                                    # ყველაზე ძვურუანუ პროდუქტუს ნახვა
    elif choice == '8':
        most_expensive = tech[0]

        for item in tech:
            if item[1] > most_expensive[1]:
                most_expensive = item

        print(most_expensive)

                                    # ნაყიდი ნივთების რაოდენობა
    elif choice == '9':
        print(f'your purchased tech len is {purch}')

                                    # ნაყიდი ტექნიკის თანხა რამდენი იყო
    elif choice == '10':
        print(f'your purchased tech money is {purch_money}')

                                    # admin panel
    elif choice == '11':
        admin_guest = input('enter password: ')

        if admin_guest == '123':
            while True:
                print('\n==== ADMIN PANEL ====')
                print('1. add product')
                print('2. remove product')
                print('3. view products')
                print('4. view most expensive product')
                print('5. view most cheapest product')
                print('6. view whole shop value')
                print('7. view sale history')
                print('8. view sale amount money')
                print('10. exit')

                choice1 = input('choose: ')

                                            # პეოდუქტის დამატება ტექში
                if choice1 == '1':
                    add_product = input('enter product name: ')
                    add_price = int(input('enter product price: '))

                    tech.append([add_product, add_price])

                    print('product added successfuly!')
                
                                            # პროდუქტის წაშლა
                elif choice1 == '2':
                    print('\nyour cart: ')
                    for i in range(len(tech)):
                        print(f'{i}. {tech[i][0]} | {tech[i][1]} - GEL')

                    remove_guset = int(input('enter product index: '))

                    if 0 <= remove_guset < len(tech):
                        r = tech[remove_guset]
                        tech.remove(r)
                        print('product removed successfuly!')
                    else:
                        print('wrong index!')

                                            # ყველა ტექნიკის ნახვა
                elif choice1 == '3':
                    print('\nproducts: ')
                    for i in range(len(tech)):
                        print(f'{i + 1}. {tech[i][0]} | {tech[i][1]} - GEL')

                                            # ყველაზე ძვირიანი ტექნიკის ნახვა
                elif choice1 == '4':
                    if len(tech) == 0:
                        print('No products!')
                    else:
                        most_expensive = tech[0]

                        for item in tech:
                            if item[1] > most_expensive[1]:
                                most_expensive = item

                    print(most_expensive)

                                            # ყველაზე იაფიანი ტექნიკის ნახვა
                elif choice1 == '5':
                    if len(tech) == 0:
                        print('No products!')
                    else:
                        most_cheapest = tech[0]

                        for item in tech:
                            if item[1] < most_cheapest[1]:
                                most_cheapest = item

                    print(most_cheapest)

                                            # მთლიანი მაღაზიის ღირებულება

                elif choice1 == '6':
                    total = 0
                    for i in tech:
                        total += i[1]
                    print(f'{total} GEL is shop total')
                
                                            # გაყიდვების ისტორიის ნახვა
                elif choice1 == '7':
                    print('\nsale history: ')
                    for i in range(len(sale_history)):
                        print(f'{i}. {sale_history[i][0]} | {sale_history[i][1]} GEL')

                                            # გაყიდული პროდუქტის რაოდენობა
                elif choice1 == '8':
                    print(f'\npurchased product len is {purch_money}.')

                                            # გამოსვლა
                elif choice1 == '9':
                    print('Goodbye!')
                    break
                else:
                    print('wrong choice!')

                                # გამოსვლა
    elif choice == '12':
        print('Goodbye!')
        break
    else:
        print('Wrong choice!')