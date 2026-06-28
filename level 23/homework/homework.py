cart = []
balance = 1000
products = [['mouse: ', 150], ['keyboard: ', 300], ['laptop: ', 1500], ['desk: ', 700]]

while True:
    print('-- MENU --')
    print('1 - add product.')
    print('2 - view cart.')
    print('3 - remove product.')
    print('4 - buy.')
    print('5 - balance.')
    print('6 - exit.')
    
    choice = input('choose menu: ')
    
    if choice == '1':
        print('products: ')
        
        for i in range(len(products)):
            print(i,products[i][0], products[i][1], 'GEL')
            
        index = int(input('Enter index: '))
            
        if index < len(products):
                cart.append(products[index])
                
                print('product added! ')
        else:
            print('wrong index')
    
    elif choice == '2':
        if len(cart) == 0:
            print('The cart is empty!')
        
        else:
            
            total = 0
            
            for i in range(len(cart)):
                
                print(i, cart[i][0], '-', cart[i][1], 'GEL')
                
                total += cart[i][1]
            print('total: ', total, 'Gel')
    
    elif choice == '3':
        if len(cart) == 0:
            print('The cart is empty!')
        
        else:
            index = int(input('Enter index: '))
            
            if index < len(cart):
                
                removed = cart.pop(index)
                
                print(removed[0], 'removed')
            
            else:
                
                print('wrong index!')
    
    elif choice == '4':
        if len(cart) == 0:
            print('The cart is empty!')
        else:
            total = 0
            
            for i in cart:
                total += i[1]
            
            print('Total price: ', total)
            
            if balance >= total:
                balance -= total
                
                print('purchase successful!!')
                print('remaining balance: ', balance)
                
                cart.clear()
            
            else:
                
                print('not enough money!!')
                
    
    elif choice == '5':
        print('balance: ', balance, 'GEL')
        
    elif choice == '6':
        
        print('goodbye!!')
        break
    else:
        print('wrong choice')
