# 3. მომხმარებელს უნდა შეეძლოს:

#    მოსწავლის დამატება
#    მოსწავლეების ნახვა
#    ქულის დამატება მოსწავლისთვის
#    საუკეთესო მოსწავლის ნახვა
#    მოსწავლის წაშლა
#    გამოსვლა

students = []
scores = []

def add_student():
    name = input('enter student name: ')
    students.append(name)
    scores.append(0)

def view_students():
    if len(students) == 0:
        print('no students!')
    else:
        for i in range(len(students)):
            print(f'{i} - {students[i]} - score: {scores[i]}')

def add_score():
    view_students()

    index = int(input('enter student index: '))

    if 0 <= index < len(students):
        point = int(input('enter score: '))
        scores[index] += point

def best_student():
    if len(students) == 0:
        print('no students!')
    else:
        best = max(scores)
        index = scores.index(best)
        print(students[index], '-', best)

def delete_student():
    view_students()

    index = int(input('enter index: '))

    if 0 <= index < len(students):
        students.pop(index)
        scores.pop(index)

while True:
    print('\n==== student ====')
    print('1.add student')
    print('2.view students')
    print('3.add score')
    print('4.best student')
    print('5.delete student')
    print('6.exit')

    choice = input('choose: ')

    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        add_score()
    elif choice == '4':
        best_student()
    elif choice == '5':
        delete_student()
    elif choice == '6':
        print('goodbye')
        break
    else:
        print('wrong choice')