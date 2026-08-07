# შექმენი წიგნების მართვის სისტემა.
# ფუნქციები
# 1. წიგნის დამატება
# მომხმარებელმა უნდა შეიყვანოს:
# Book Name
# Author
# Year
# Pages
# Price
# სტატუსი ავტომატურად იყოს:
# Available
# 2. ყველა წიგნის ნახვა
# გამოიტანოს ყველა წიგნი.
# მაგალითად:
# Book: Harry Potter
# Author: J.K. Rowling
# Year: 1997
# Pages: 350
# Price: 35
# Status: Available
# 3. წიგნის წაშლა
# მომხმარებელი შეიყვანს წიგნის სახელს.
# თუ არსებობს
# Book deleted
# თუ არ არსებობს
# Book not found
# 4. წიგნის გაყიდვა
# მომხმარებელი შეიყვანს წიგნის სახელს.
# თუ მოიძებნა
# Status = Sold
# 5. ყველაზე სქელი წიგნი
# იპოვოს ყველაზე მეტი გვერდის მქონე წიგნი.
# 6. ყველაზე ძვირიანი წიგნი
# იპოვოს ყველაზე მაღალი ფასის მქონე წიგნი.
# 7. ყველა წიგნის ჯამური ღირებულება
# Total price: XXX GEL
# 8. გამოსვლა


library = []

def none():
    if len(library) == 0:
        print('library is empty!')

# --------- წიგნის დამატება
def add_book():
    print('\nadd book')

    book_name = input('book name: ')
    author = input('enter author: ')
    year = int(input('enter book year: '))
    pages = int(input('enter book pages: '))
    price = int(input('enter book price: '))

    library.append([book_name, author, year, pages, price])

    print('book added successfuly!')


# -------- ყველა წიგნის ნახვა
def view_books():
    if len(library) == 0:
        print('library is empty!')
    else:
        print('\nbooks: ')
        for i in range(len(library)):
            print(f'{i}. book name - {library[i][0]} | book author - {library[i][1]} | book year - {library[i][2]} | book pages - {library[i][3]} | book price - {library[i][4]}')


# -------- წიგნის წაშლა
def remove_book():
    name = input("Enter book name: ")

    for i in library:
        if i[0].lower() == name.lower():
            library.remove(i)
            print("Book deleted.")
            return

    print("Book not found) found.\n")


# -------- წიგნის გაყიდვა
def sell_book():
    name = input("Enter book name: ")

    for i in library:
        if i[0].lower() == name.lower():
            library.remove(i)
            print("Book sold.")
            return

    print("Book not found) found.\n")


# -------- ყველაზე სქელი წიგნი
def biggest_book():
    none()

    big = library[0]
    for i in library:
        if i[3] > big[3]:
            big = i
    
    print('\n==== BIGGEST BOOK ====')
    print('book name - ', big[0])
    print('book author - ', big[1])
    print('book year - ', big[2])
    print('book pages - ', big[3])
    print('book price - ', big[4])


# -------- ყველაზე ძვირიანი წიგნი
def expensive_book():
    none()

    exp = library[0]
    for i in library:
        if i[3] > exp[3]:
            exp = i
    
    print('\n==== MOST EXPENSIVE BOOK ====')
    print('book name - ', exp[0])
    print('book author - ', exp[1])
    print('book year - ', exp[2])
    print('book pages - ', exp[3])
    print('book price - ', exp[4])


# -------- ყველა წიგნის ჯამური თანხა
def all_book():
    none()

    total = 0

    for i in library:
        total += i[4]
    
    print(f'library total book price is {total} GEL')


while True:
    print('\n==== LIBRARY ====')
    print('1. add book')
    print('2. view books')
    print('3. remove book')
    print('4. sell book')
    print('5. view biggest book')
    print('6. view most expensive book')
    print('7. view library book price')
    print('8. Exit')

    choice = input('choose: ')

    if choice == '1':
        add_book()
    elif choice == '2':
        view_books()
    elif choice == '3':
        remove_book()
    elif choice == '4':
        sell_book()
    elif choice == '5':
        biggest_book()
    elif choice == '6':
        expensive_book()
    elif choice == '7':
        all_book()
    elif choice == '8':
        print('GoodBye!')
        break
    else:
        print('\nwrong choice!')