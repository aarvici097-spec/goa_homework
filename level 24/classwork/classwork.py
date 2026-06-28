# შექმენი კინოს ბილეთების სისტემა.

# მომხმარებელს უნდა შეეძლოს:

# ფილმების ნახვა
# ბილეთის დამატება
# დაჯავშნილი ბილეთების ნახვა
# ბილეთის გაუქმება
# ბილეთების ყიდვა
# ბალანსის ნახვა
# გამოსვლა
# პირობები:
# მომხმარებელს თავიდან აქვს 500 GEL
# ფილმები და ფასები ინახება სიაში
# თუ მომხმარებელს საკმარისი თანხა არ აქვს -- დაიბეჭდოს "not enough money"
# ყიდვის შემდეგ ბილეთები გასუფთავდეს
# არასწორი ინდექსის შემთხვევაში -- "wrong index"


tickets = []
balance = 500

movie = [['avatar: ', 40], ['wonder: ', 30], ['spider-man: ', 45], ['avatar 2: ', 55], ['future', 20]]

while True:
    print('---MENU---')
    print('1 - Movies ')
    print('2 - Add ticket ')
    print('3 - view ')
    print('4 - Remove ')
    print('5 - Buy ')
    print('6 - Balance ')
    print('7 - Exit ')

    choice = input('აირჩიე : ')

    if choice == '1':
        print('Movies : ')

        for i in range(len(movie)):
            print(i, movie[i][0], movie[i][1], 'GEL')
    elif choice == '2':

        if len(tickets) >= 5:
            print('maximum 5 tickets allowed!!')
        else:
            for i in range(len(movie)):
                print(i, movie[i][0], movie[i][1], 'GEL')

            index = int(input('აირჩიე ფილმი ინდექსით: '))

            if index < len(movie):
                tickets.append(index)
            else:
                print('Wrong index!!')
            print('ticket added.')


    elif choice == '3':

        if tickets == 0:
            print('cart is empty!')
        else:
            total = 0
            for i in range(len(tickets)):
                print(i, tickets[i][0], tickets[i][1], 'GEL')

            total += tickets[i][1]


    elif choice == '4':
        if tickets == 0:
            print('cart is empty!')
        else:
            remove = int(input('აირჩიე რომელი ფილმი ამოვარდეს ინდექსით: '))
            for i in range(len(tickets)):
                print(i, tickets[i][0], tickets[i][1], 'GEL')
            if remove < len(tickets):
                remove.pop(len(tickets))
            else:
                print('wrong index!!')
            print('Removed!!')

    elif choice == '5':
        if tickets == 0:
            print('cart is empty!')
        


# 22:46
# tickets = []
# balance = 500

# movies = [['Mr.robot: ', 25], ['from: ', 45], ['hacker: ', 60], ['avatar: ', 55]]

# while True:
#     print('-- CINEMA MENU --')
#     print('1 - view movies')
#     print('2 - add ticket')
#     print('3 - view tickets')
#     print('4 - remove tickets')
#     print('5 - buy tickets')
#     print('6 - balance')
#     print('7 - exit')
    
#     choice = input('choose: ')
    
#     if choice == '1':
#         print('-- MOVIES --')
        
#         for i in range(len(movies)):
#             print(i, '-', movies[i][0], '-', movies[i][1], 'GEL')
    
#     elif choice == '2':
#         if len(tickets) >= 5:
#             print('Maximum 5 tickets allowed')
#         else:
#             print('-- MOVIES --')
            
#             for i in range(len(movies)):
#                 print(i, '-', movies[i][0], '-', movies[i][1], 'GEL')
            
#             index = int(input('Enter movie index: '))
            
#             if index < len(movies):
#                 tickets.append(movies[index])
#                 print('Ticket add')
#             else:
#                 print('Wrong index!!')
                            
    
#     elif choice == '3':
#         if len(tickets) == 0:
#             print('Cart is empty!!')
#         else:
            
#             total = 0
#             print('Your tickets')
            
#             for i in range(len(ticket)):
#                 print(i, '-', ticket[i][0], '-', ticket[i][1], 'GEL')
                
#                 total += ticket[i][1]
#             print('Total: ', total, 'GEL')
    
#     elif choice == '4':
#         if len(tickets) == 0:
#             print('Cart is empty!!')
#         else:
#             index = int(input('Enter ticket index: '))
            
#             if index < len(tickets):
#                 removed = tickets.pop(index)
                
#                 print(removed[0], 'Removed!!')
            
#             else:
                
#                 print('wrong index!!')
    
#     elif choice == '5':
        
#         if len(tickets) == 0:
#             print('Cart is empty!!')
#         else:
#             total = 0
            
#             for i in tickets:
#                 total += i[1]
                
#             if total > 100:
#                 discount = total * 0.10
#                 total -= discount
                
#                 print('10% - discount applied')
#             print('Final price: ', total, 'GEL')
            
#             if balance >= total:
                
#                 balance -= total
                
#                 print('Purchase succesfull!!')
#                 print('remaining balance: ', balance, 'Gel')
                
#                 tickets.clear()
            
            
#             else:
                
#                 print('Not enough money')
    
#     elif choice == '6':
#         print('Balance: ', balance, 'GEL')
        
#     elif choice == '7':
#         print('gooodbyeee!!')
#         break
    
#     else:
#         print('Wrong choice')












