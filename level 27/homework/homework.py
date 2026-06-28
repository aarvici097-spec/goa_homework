# 1. მომხმარებელს უნდა შეეძლოს:
#    ალბომის დამატება
#    ალბომების ნახვა
#    ალბომის წაშლა
#    ალბომის ძებნა
#    გამოსვლა

album = []

def chek():
    if len(album) == 0:
        print('\nalbum is empty')

def view_album():
    chek()

    print('\nYour album: ')
    for i in range(len(album)):
        print(f'{i} - {album[i]}')

def add_album():
    guest_add = input('enter album: ')
    album.append(guest_add)
    print('\nalbum added successfuly!!')

    chek()

def remove_album():
    print('\nremove album: ')
    chek()
    guest_remove = int(input('enter index of album to remove: '))

    if 0 <= guest_remove < len(album):
        r = album[guest_remove]
        album.remove(r)
        print('album removed successfuly!!')

    else:
        print('wrong index!!')

def search_album():
    print('\nsearch album: ')
    search = input('enter album name: ')

    if search in album:
        print('album is found!!')
    else:
        print('album not found!')
    
while True:
    print('\n==== ALBUM ====')
    print('1. view album')
    print('2. add album')
    print('3. search album')
    print('4. remove album')
    print('5. Exit')

    choice = input('choose: ')

    if choice == '1':
        view_album()
    elif choice == '2':
        add_album()
    elif choice == '3':
        search_album()
    elif choice == '4':
        remove_album()
    elif choice == '5':
        print('GoodBye!!')
        break
    else:
        print('wrong choice!!')