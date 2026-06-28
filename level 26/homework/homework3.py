# 3.მომხმარებელს უნდა შეეძლოს:

# სიმღერის დამატება
# ფლეილისტის ნახვა
# სიმღერის წაშლა
# ფლეილისტის გასუფთავება
# გამოსვლა

play_list = []

#ფლეი ლისტის შემოწმება
def show_playlist():
    if len(play_list) == 0:
        print('\nplaylist is empty!')

#ფლეილისტის ნახვა
def view_play_list():
    show_playlist()

    print('\nYour current play list: ')

    for i in play_list:
        print(f'{i}')

#მუსიკის დამატება
def add_music():
    music = input('enter music: ')
    play_list.append(music)
    print('music added successfuly!')

#მუსიკის ამოშლა
def remove_music():
    if len(play_list) == 0:
        print('\nplaylist is empty!')

    else:
        for i in range(len(play_list)):
            print(f'{i} - {play_list[i]}')

        remove = int(input('enter music index: '))

        if 0 <= remove < len(play_list):
            removee = play_list[remove]

            play_list.remove(removee)

            print('music removed successfuly!')
        else:
            print('wrong index!')

#ფლეი ლისტის გასუფთავება
def clear_playlist():
    show_playlist()

    ask = input('do you want to clear your playlist? (yes or no): ')

    if ask == 'yes':
        play_list.clear()
        print('playlist cleared successfuly!')


while True:
    print('\n==== PLAYLIST ====')
    print('1. show playlist')
    print('2. add music')
    print('3. remove music')
    print('4. clear playlist')
    print('5. Exit')

    choice = input('choose: ')

    if choice == '1':
        view_play_list()
    elif choice == '2':
        add_music()
    elif choice == '3':
        remove_music()
    elif choice == '4':
        clear_playlist()
    elif choice == '5':
        print('GoodBye!')
        break
    else:
        print('wrong choice!')