# 2. მომხმარებელს უნდა შეეძლოს:

#    ფილმის დამატება
#    ფილმების ნახვა
#    ნანახად მონიშვნა
#    ფილმის წაშლა
#    გამოსვლა

movie = ['spider-man', 'avatar', 'flash', 'superman', 'wonder']
watch_list = []

def view_movies():
    print('\nMovies: ')

    for i in range(len(movie)):
        print(f'{i + 1} - {movie[i]}')

def watched():
    view_movies()
    guest = input('enter index of watched movie: ')

    if guest in movie:
        w = movie[guest]
        watch_list.append(w)

        print('movie added successfuly!!')
    else:
        print('wrond index')

def add_movie():
    guest = input('enter movie name: ')
    movie.append(guest)

    print('movie added successfuly!!')

def remove_movie():
    print('\nyour watch list: ')

    for y in range(len(watch_list)):
        print(f'{y} - {watch_list[y]}')

    guest = int(input('enter index to remove: '))

    if 0 <= guest < len(watch_list):
        r = watch_list[guest]
        watch_list.remove(r)

        print('movie removed successfuly!!')

while True:
    print('\n==== moives ====')
    print('1. view movies')
    print('2. add movie')
    print('3. add movie to watchlist')
    print('4. remove movie')
    print('5. Exit')

    choice = input('choose: ')

    if choice == '1':
        view_movies()
    elif choice == '2':
        add_movie()
    elif choice == '3':
        watched()
    elif choice == '4':
        remove_movie()
    elif choice == '5':
        print('Goodbye')
        break
    else:
        print('wrong choice!!')