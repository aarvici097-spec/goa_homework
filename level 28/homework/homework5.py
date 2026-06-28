# 5. მომხმარებელს უნდა შეეძლოს:
#    პროდუქტის დამატება საწყობში
#    პროდუქტების ნახვა
#    პროდუქტის წაშლა
#    პროდუქტის ძებნა
#    საწყობის გასუფთავება
#    გამოსვლა

sawyobi = []

def chek():
    if len(sawyobi) == 0:
        print('its empty!')

def view():
    chek()

    print('sawyobi: ')
    for i in range(len(sawyobi)):
        print(f'{i} - {sawyobi[i]}')

def add():
    add = input('add: ')
    sawyobi.append(add)
    print('added!')

def remove():
    chek()
    print('sawyobi: ')
    for i in range(len(sawyobi)):
        print(f'{i} - {sawyobi[i]}')
    
    wash = int(input('enter index: '))
    if 0 <= wash < len(sawyobi):
        w = sawyobi[wash]
        sawyobi.remove(w)
        print('removed!')
    else:
        print('wrong index!')

def find():
    chek()
    fin = input('enter product name')
    if fin in sawyobi:
        print('product founded!')
    else:
        print('not found!')

def clearr():
    h = input('are you sure you want to celar? (yes or no)')

    if h == 'yes':
        sawyobi.clear()
        print('clear!')

while True:
    print('\n==== STUDENTS ====')
    print('1. view sawyobi')
    print('2. add product')
    print('3. find product')
    print('4. remove product')
    print('5. clear')
    print('6. Exit')

    choice = input('choose: ')

    if choice == '1':
        view()
    elif choice == '2':
        add()
    elif choice == '3':
        find()
    elif choice == '4':
        remove()
    elif choice == '5':
        clearr()
    elif choice == '6':
        print('goodbye!')
        break
    else:
        print('wrong choice')