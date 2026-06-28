# 2. მომხმარებელს უნდა შეეძლოს:
#    კერძის დამატება შეკვეთაში
#    შეკვეთების ნახვა
#    კერძის წაშლა
#    შეკვეთის გასუფთავება
#    გამოსვლა

cheks= []

def chek():
    if len(cheks) == 0:
        print('\nchek is empty!!')

def view_chek():
    chek()

    print('\nYour chek: ')
    for i in range(len(cheks)):
        print(f'{i} - {cheks[i]}')

def add_chek():
    guest_add = input('enter chek: ')
    cheks.append(guest_add)
    print('\nchek added successfuly!!')

    chek()

def remove_chek():
    print('\nremove chek: ')
    chek()
    guest_remove = int(input('enter index of chek to remove: '))

    if 0 <= guest_remove < len(chek):
        r = chek[guest_remove]
        chek.remove(r)
        print('chek removed successfuly!!')

    else:
        print('wrong index!!')

def search_chek():
    print('\nsearch chek: ')
    search = input('enter chek name: ')

    if search in chek:
        print('chek is found!!')
    else:
        print('chek not found!')
    
while True:
    print('\n==== MENU ====')
    print('1. view chek')
    print('2. add chek')
    print('3. search chek')
    print('4. remove chek')
    print('5. Exit')

    choice = input('choose: ')

    if choice == '1':
        view_chek()
    elif choice == '2':
        add_chek()
    elif choice == '3':
        search_chek()
    elif choice == '4':
        remove_chek()
    elif choice == '5':
        print('GoodBye!!')
        break
    else:
        print('wrong choice!!')