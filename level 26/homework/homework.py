# 1. მომხმარებელს უნდა შეეძლოს:

# დავალების დამატება
# დავალებების ნახვა
# დავალების წაშლა
# გამოსვლა

workout = ['10km run', 'go to gym', 'swimming', 'eat', 'study']

while True:
    print('\n==== QUESTS ====')
    print('1. view quests')
    print('2. add quests')
    print('3. remove quests')
    print('4. exit')

    choice = input('choose: ')

    if choice == '1':
        print('\nYour quests: ')
        for i in range(len(workout)):
            print(f'{i + 1} - {workout[i]}')

    elif choice == '2':
        print('\nAdd quests: ')

        add_quest = input('enter quest: ')
        workout.append(add_quest)

        print('quest added successfuly!')

    elif choice == '3':
        print('\nYour quests: ')
        for i in range(len(workout)):
            print(f'{i} - {workout[i]}')
        
        remove = int(input('enter quest index to remove: '))

        if 0 <= remove < len(workout):
            remove_index = workout[remove]
            workout.remove(remove_index)

            print('quest removed successfuly!')

        else:
            print('wrong index!')
        
    elif choice == '4':
        print('GoodBye!')
        break

    else:
        print('wrong choice!')