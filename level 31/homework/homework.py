# 1. მომხმარებელს უნდა შეეძლოს:

#    წიგნის დამატება 
#    წიგნების ნახვა
#    წიგნისთვის რეიტინგის დამატება
#    ყველაზე მაღალი რეიტინგის მქონე წიგნის ნახვა
#    წიგნის წაშლა
#    გამოსვლა


books = []
ratings = []

def add_book():
    name = input('enter book name: ')
    books.append(name)
    ratings.append(0)

def view_books():
    if len(books) == 0:
        print('no books!')
    else:
        for i in range(len(books)):
            print(f'{i} - {books[i]} - rating: {ratings[i]}')

def add_rating():
    view_books()

    index = int(input('enter book index: '))

    if 0 <= index < len(books):
        points = int(input('enter rating: '))
        ratings[index] += points

def best_book():
    if len(books) == 0:
        print('no books!')
    else:
        best = max(ratings)
        index = ratings.index(best)
        print(books[index], '-', best)

def delete_book():
    view_books()

    index = int(input('enter index: '))

    if 0 <= index < len(books):
        books.pop(index)
        ratings.pop(index)

while True:
    print('==== library ====')
    print('1.add book')
    print('2.view books')
    print('3.add rating')
    print('4.best book')
    print('5.delete book')
    print('6.exit')

    choice = input('choose: ')

    if choice == '1':
        add_book()
    elif choice == '2':
        view_books()
    elif choice == '3':
        add_rating()
    elif choice == '4':
        best_book()
    elif choice == '5':
        delete_book()
    elif choice == '6':
        print('goodbye')
        break
    else:
        print('wrong choice!!')