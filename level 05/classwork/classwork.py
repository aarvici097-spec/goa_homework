# 1) მომხმარებელს შემოაყვანინეთ რიცხვი და შეამოწმეთ:

# თუ დადებითია -> "positive"
# თუ უარყოფითია -> "negative"
# თუ ნულის ტოლია -> "zero"

# num = int(input('შეიყვანე ციფრი: '))

# if num > 0:
#     print('positive')
# elif num < 0:
#     print('negative')
# else:
#     print('zero')


# 2) შექმენი ცვლადი სადაც შეინახავ პაროლს და შემდეგ მომხარებელს შემოაყვანინე
#  პაროლი და სანამ მომხარებელი არასწორს პაროლს შემოიყვანს დაუწერე რომ არასწორია და თავიდან შემოაყვანინე პაროლი

# password = 'GOA'

# guest = input('შეიყვანე პაროლი: ')
# while guest != password:
#     guest = input('არასწორია პაროლი: ')
# print('passwprd is corრეცტ')

#3. 
# შექმენი ლუწი კენტობის დავალება(ჩვენ რაც გავაკეთეთ)

# num = int(input('შეიყვანე ციფრი: '))
# if num % 2 == 0:
#     print('ეს არის ლუწი')
# else:
#     print('ეს არის კენტი')

#4. 
# 4)მომხარებელს შემოაყვანინე ქულა თუ ქულა 90 ზე მაღალია გამოიტანე your score is A,
#  თუ 80 ზე მაღალია გამოიტანე Your score is B და თუ 70 ზე მაღალია გამოიტანე Your score is C
# სხვა შემთხვევაში გამოიყანე Your score is F

student = int(input('შეიყვანე შენი ქულა: '))
if student >= 90:
    print('your sccore is A')
elif student >= 80:
    print('your score is B')
elif student >= 70:
    print('your score is c')
else:
    print('your score is F')