# 1. მომხმარებელს უნდა შეეძლოს:
#    კლასში მოსწავლის დამატება
#    მოსწავლის ნახვა
#    ქულების დამატება
#    საშუალო ქულის გამოთვლა
#    მოსწავლის წაშლა
#    გამოსვლა

students = []
scors = []

def add():
    name = input('enter student name: ')
    students.append(name)
    scors.append(0)
    print('student added!!')

def view_student():
    if len(students) == 0:
        print('no student!!')

    else:
        for i in range(len(students)):
            print(f'{i}. {students[i]} - {scors[i]} ქულა.')
    
def add_scors():
    name = input('Who are you adding points for? ')
    
    if name in students:
        index = students.index(name)
        score = int(input('Enter score: '))
        scors[index] = score
        print('added score!!')
    else:
        print('student not found!')

def sum_score():
    summ = sum(scors) / len(scors)

    print(f'this is students sum: {summ}')

def remove_student():
    if len(students) == 0:
        print('no student!!')

    else:
        for i in range(len(students)):
            print(f'{i}. {students[i]} - {scors[i]} ქულა.')

    remove = int(input('enter index to remove: '))

    if 0 <= remove < len(students):
        r = students[remove]
        students.remove(r)
        print('student removed!')
    else:
        print('wrong index!!')

while True:
    print('\n==== EXAM ====')
    print('1. add student')
    print('2. add score')
    print('3. view student')
    print('4. view sum')
    print('5. remove student')
    print('6. exit')

    choice = input('choose: ')

    if choice == '1':
        add()
    elif choice == '2':
        add_scors()
    elif choice == '3':
        view_student()
    elif choice == '4':
        sum_score()
    elif choice == '5':
        remove_student()
    elif choice == '6':
        print('goodbye')
        break
    else:
        print('wrong choice!!')