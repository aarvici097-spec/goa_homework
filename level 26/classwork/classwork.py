# ბიბლიოთეკის სისტემა

# მომხმარებელს უნდა შეეძლოს:

# წიგნების ნახვა
# წიგნის აღება
# აღებული წიგნების ნახვა
# წიგნის დაბრუნება
# გამოსვლა


library = ['wonder', 'deep', 'mafia', 'spider-man', 'Avatar']
history = []
box = []

#ბიბლიოთეკის ნახვა
def view_library():
    print('\nLibrary: ')

    print('books: ')
    for book in library:
        print(book)

#წიგნების აღება
def get_book():
    print('\nBooks: ')
    for i in library:
        print(i)

    guest = input('enter name of the book: ')

    if guest == library[i]:
        history.append(guest)
        library.remove(guest)
    else:
        print('we dont have that book!')

#აღებული წიგნების ნახვა
def view_books():
    if len(history) == 0:
        print('You dont have books!')
    else:
        print('\nYour Books: ')
        for historys in history:
            print(history)

#წიგნების დაბრუნება
def book_return():
    if len(box) == 0:
        print('You dont have books!')
    else:
        returnn = input('enter name of the book you want to return: ')

        if returnn == library:
            print('you dont have this book!')
        
        box.remove(returnn)
        library.append(returnn)

#მენიუ
while True:
    print('\n====MENU====')
    print('1 - view books')
    print('2 - take books')
    print('3 - view books you take')
    print('4 - return books')
    print('5 - Exit')

    choice = input('choose: ')

    if choice == '1':
        view_library()

    elif choice == '2':
        get_book()

    elif choice == '3':
        view_books()
    
    elif choice == '4':
        book_return()

    elif choice == '5':
        print('GoodBye!')
        break
    else:
        print('Invalid choice!')