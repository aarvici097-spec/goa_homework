# 3. მომხმარებელს უნდა შეეძლოს:
#    მოსწავლის დამატება
#    მოსწავლეების ნახვა
#    მოსწავლის მონიშვნა დასწრებულად
#    მოსწავლის წაშლა
#    გამოსვლა

student = []
marks = []

def chek():
    if len(student) == 0:
        print('\nno student!')

def view_student():
    chek()

    print('\nstudents: ')
    for i in range(len(student)):
        print(f'{i} - {student[i]}')

def add_student():
    
    add = input('enter student name: ')
    student.append(add)
    print('student added!')

def mark_student():
    chek()

    print('\nstudents: ')
    for i in range(len(student)):
        print(f'{i} - {student[i]}')

    mark = int(input('enter student index to mark'))

    if 0 <= mark < len(student):
        m = student[mark]
        marks.append(m)
        print('student marked!')
    else:
        print('wrong index!')

def remove_student():
    chek()

    print('\nstudents: ')
    for i in range(len(student)):
        print(f'{i} - {student[i]}')
    
    remove = int(input('enter index: '))

    if 0 <= remove < len(student):
        r = student[remove]
        student.remove(r)
        print('student removed successfuly!')
    else:
        print('wrong index!')

while True:
    print('\n==== STUDENTS ====')
    print('1. view students')
    print('2. add students')
    print('3. mark students')
    print('4. remove students')
    print('5. Exit')

    choice = input('choose: ')

    if choice == '1':
        view_student()
    elif choice == '2':
        add_student()
    elif choice == '3':
        mark_student()
    elif choice == '4':
        remove_student()
    elif choice == '5':
        print('goodbye!')
        break
    else:
        print('wrong choice')