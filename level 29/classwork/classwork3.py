# 3. მომხმარებელს უნდა შეეძლოს:
#    საჩუქრის დამატება
#    საჩუქრის ნახვა
#    საჩუქრის მონიშნვა შეძენილად
#    შეძენილი საჩუქრის ნახვა
#    საჩუქრის წაშლა
#    გამოსვლა

present = []
bought = []

def chek():
    if len(present) == 0:
        print('no present!')

def view_present():
    chek()

    print('\nyour prresents: ')
    for i in range(len(present)):
        print(f'{i} - {present[i]}')

def add_present():
    name = input('enter present name: ')
    present.append(name)
    print('present added!')

def mark_present():
    view_present()
    
    name = int(input('enter present index to mark: '))

    if 0 <= name < len(present):
        m = present[name]
        bought.append(m)
        print('present added successfuly!')
    else:
        print('wrong index!')

def view_mark():
    if len(bought) == 0:
        print('no marked present!')
    else:
        print('\nyour marked prresents: ')
        for i in range(len(bought)):
            print(f'{i} - {bought[i]}')

def remove_present():
    chek()

    print('\nyour prresents: ')
    for i in range(len(bought)):
        print(f'{i} - {bought[i]}')
    name = int(input('enter index to remove: '))
    if 0 <= name < len(bought):
        r = bought[name]
        bought.remove(r)
        print('present unmarked!')
    else:
        print('wrong index')

while True:
    print('\n==== toy shop ====')
    print('1. add toy')
    print('2. view toy')
    print('3. buy toy')
    print('4. view marked toy')
    print('5. remove present')
    print('6. exit')

    choice = input('choose: ')

    if choice == '1':
        add_present()
    elif choice == '2':
        view_present()
    elif choice == '3':
        mark_present()
    elif choice == '4':
        view_mark()
    elif choice == '5':
        remove_present()
    elif choice == '6':
        print('goodbye')
        break
    else:
        print('wrong choice!')