# 1. მომხმარებელს აქვს მხოლოდ 3 ცდა სწორი PIN კოდის შესაყვანად.
#    სწორი PIN: 4231
#    თუ სწორად შეიყვანე: Access os gramted
#    თუ არასწორია შეიყვანე: The account has been blocked

# pas = 4321
# i = 0

# while i < 3:
#     guest = int(input('შეიყვანე პაროლი : '))
#     if guest != pas:
#         print('The account has been blocked')
#     elif guest == pas:
#         print(' Access os gramted')
#     else:
#         print('ცდა ამოგეწურა.')
#     i += 1


# 2. მომხმარებელმა უნდა შეიყვანოს რიცხვები.
#    პროგრამა უნდა გაგრძელდეს მანამ, სანამ მომხმარებელი არ დაწერს: stop = ს
#    ბოლოს დაბეჭდე ყველა შეყვანილი რიცხვის ჯამი


# total = 0
# while True:
#     guess = input('შეიყვანე ციფრები თუარადა დაწერე (stop) : ')
#     if guess == 'stop':
#         break
    
#     guess = int(guess)
#     total += guess

# print(total)


# 3. პროგრამაში ჩაწერე საიდუმლო რიცხვი
#    მომხმარებელმა უნდა გამოიცნოს რიცხვი:
#    თუ პატარაა შეიყვანე: bigger
#    თუ დიდია შეიყვანე: smaller
#    თუ სწორია: correct

# secret = 43

# while True:
#     gues = int(input('გამოიცანი რიცხვი : '))

#     if gues < secret:
#         print('bigger')
#     elif gues > secret:
#         print('smaller')
#     else:
#         print('correct')
#         break


# 4. შექმენი ბანკომატის სისტემა, გაქვს ბალანსი 1000$, while ციკლით გააკეთე მენიუ:
#    1 - ბალანსი
#    2 - თანხის შეტანა
#    3 - თანხის გამოტანა
#    4 - გამოსვლა 
#    პროგრამამ უნდა განაახლოს ბალანსი

# balance = 1000

# while True:
#     print('1-balance')
#     print('2-თანხის შეტანა')
#     print('3-თანხის გამოტანა')
#     print('4-გამოსვლა')

#     choose = input('აირჩიე რომელიც გინდა : ') 
#     if choose == '1':
#         print('ბალანსი - ', balance)
#     elif choose == '2':
#         shetana = int(input('შეიტანე თანხა : '))
#         balance += shetana
#         print(balance)
#     elif choose == '3':
#         take_out = int(input('გამოიტანე თანხა : '))
#         if take_out > balance:
#             print('არასასაკმარისი თანხა გაქ.')
#         else:
#             balance -= take_out
#         print(balance)
#     else:
#         print(balance)
#         break


#  დაუმატე ბალანსის სისტემა ყიდვის სისტემა და თუ არასაკმარისი თანხა არის ვერ შეძლებს ყიდვას

cart = []
balance = 200
products = ['cola', 1,70,  'chips', 4,  'meat', 35,  'monitor', 110,  'mouse', 20,  'water', 0.60,  'toy car', 10]

while True:
    print('-- MENU --')
    print('1 - add')
    print('2 - view')
    print('3 - remove')
    print('4 - buy')
    print('5 - balance')
    print('6 - exit')
    
    
    choice = input('choose: ')
    
    if choice == '1':
        product = input('choose your product: ')
        
        cart.append(product)
        
        print('has been added')
    
    elif choice == '2':
        if len(cart) == 0:
            print('the cart is empty!!')
        else:
            for i in range(len(cart)):
                print(i, cart[i])
    
    elif choice == '3':
        if len(cart) == 0:
            print('the cart is empty!!')
        else:
            
            index = int(input('Enter index: '))
            
            if index < len(cart):
                removed = cart.pop(index)
                print(removed, 'deleted')
            
            else:
                
                print('wrong index!!!')
    
    




    elif choice == '6':
        print('goodbye!')
        break
    
    else:
        print('wrong choice!!')