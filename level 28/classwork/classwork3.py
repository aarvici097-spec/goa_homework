# 4. მომხმარებელს უნდა შეეძლოს:

#    მონაწილის დამატება
#    მონაწილეების ნახვა
#    მონაწილის წაშლა
#    მონაწილის ძებნა
#    გამოსვლა

guy = []

def tryy():
    if len(guy) == 0:
        print('no guy')

def view_guy():
    tryy()

    for i in range(len(guy)):
        print(f'{i} - {guy[i]}')

def add_guy():
    tryy()

    guest = input('enter guys name: ')

    if 0 <= guest < len(guy):
        a = guy[guest]
        guy.append(a)
        print('guy added')

def remove_guy():
    tryy()

    remove = int(input('enter index: '))

    if 0 <= remove < len(guy):
        w = guy[remove]
        guy.remove(w)
        print('guy removed')

def find_guy():
    guest = input('enter guy name: ')
    if guest in guy:
        print('guy founded')
    else:
        ('guy not founded')

while True:
    print('\n==== guys ====')
    print('1. view guys')
    print('2. add guy')
    print('3. remove guy')
    print('4. find guy')
    print('5. exit')

    choice = input('choose: ')

    if choice == '1':
        view_guy()
    elif choice == '2':
        add_guy()
    elif choice == '3':
        remove_guy()
    elif choice == '4':
        find_guy()
    elif choice == '5':
        print('Goodbye')
        break
    else:
        print('wrong choice!!')