# მომხმარებელს უნდა შეეძლოს:

# თამაშების ნახვა
# თამაშის ყიდვა
# ბალანსის ნახვა
# ბალანსის შევსება
# ნაყიდი თამაშების ნახვა
# გამოსვლა

game = [['minecraft', 80], ['the forest', 50], ['farcry primal', 110], ['GTA V', 60]]
balance = 300
history = []

while True:
    print('\n==== GAME SHOP ====')
    print('1. view games')
    print('2. buy game')
    print('3. view balance')
    print('4. add balance')
    print('5. view history')

    choice = input('choose: ')

    if choice == '1':
        print('\nGames: ')
        for i in range(len(game)):
            print(f'{i + 1}. {game[i][0]} | {game[i][1]} - GEL')
    
    elif choice == '2':
        print('\nGames: ')
        for i in range(len(game)):
            print(f'{i}. {game[i][0]} | {game[i][1]} - GEL')

        guest_buy = int(input('enter game index: '))

        if 0 <= guest_buy < len(game):
            games = game[guest_buy]
            history.append(games)
            game.remove(games)
            balance -= games[1]

            print('game bought successfuly!')

        elif balance < games[1]:
            print('not enough money!')

        else:
            print('wrong index!')

    elif choice == '3':
        print(f'your balance - {balance} GEL')
        
    elif choice == '4':
        guest = int(input('enter money amount: '))

        balance += guest
    
    elif choice == '5':
        print('your purchased games: ')
        for i in range(len(history)):
            print(f'{i}. {history[i][0]}')
    
    elif choice == '6':
        print('GoodBye!')
        break
    else:
        print('wrong index!')