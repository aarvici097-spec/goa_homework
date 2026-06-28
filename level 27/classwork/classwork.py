# 1. შექმენი პროგრამა, სადაც მოცემულია ფილმების სია და მათი ბილეთების ფასები.
#    მომხმარებელი წერს ფილმის სახელს.

#    პროგრამამ უნდა:

#    იპოვოს ფილმის ინდექსი index()-ით.
#    ამოიღოს შესაბამისი ფასი.
#    დაბეჭდოს ფასი.
# შედგენა


movies = ['spider-man', 'avatar', 'woder', 'superman']
prices = [80, 90, 50, 70]

while True:
    print('\n---- cavea ----')
    print('1. view movies')
    print('2. buy ticket')
    print('3. exit')

    choise = input('choose: ')

    if choise == '1':
        print('\n---- Movies ----')

        for i in range(len(movies)):
            print(f'{i + 1}. {movies[i]} - {prices[i]}')

    elif choise == '2':
        movie = input('enter movie name: ')
        if movie in movies:
            index = movies.index(movie)
            print('ticket price: ', prices[index], 'GEL')

            buy = input('\ndo you want to buy that movie ticket? (yes or no): ')

            if buy == 'yes':
                print('ticket purchesed')
            else:
                print('canceled')
        else:
            print('movie not found!')
    elif choise == '3':
        print('goodBye!')
        break

    else:
        print('invalid choise')

