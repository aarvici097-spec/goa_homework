# 1. მანქანის დამატება
# მომხმარებელმა უნდა შეიყვანოს:
# Car Name (მანქანის სახელი)
# Brand (ბრენდი)
# Year (გამოშვების წელი)
# Horse Power (ცხენის ძალა)
# Price (ფასი)
# დამატების შემდეგ მანქანის სტატუსი ავტომატურად იყოს:
# Available
# 2. ყველა მანქანის ნახვა
# პროგრამამ უნდა აჩვენოს ყველა დამატებული მანქანა:
# მაგალითად:
# Name: M5
# Brand: BMW
# Year: 2022
# Horse Power: 600
# Price: 80000
# Status: Available
# 3. მანქანის წაშლა
# მომხმარებელმა უნდა შეიყვანოს მანქანის სახელი.
# თუ არსებობს:
# Car deleted
# თუ არ არსებობს:
# Car not found
# 4. მანქანის გაყიდვა
# მომხმარებელი შეიყვანს მანქანის სახელს.
# თუ მანქანა მოიძებნა სტატუსი შეიცვალოს:
# Sold
# 5. ყველაზე ძლიერი მანქანის ნახვა
# პროგრამამ იპოვოს მანქანა, რომელსაც ყველაზე მეტი Horse Power აქვს.
# 6. ყველაზე ძვირიანი მანქანის ნახვა
# პროგრამამ იპოვოს ყველაზე მაღალი ფასის მქონე მანქანა.
# 7. ყველა მანქანის ჯამური ღირებულება
# გამოთვალოს ყველა მანქანის ფასი ერთად.
# მაგალითად:
# Total price: 250000 GEL
# 8. გამოსვლა
# პროგრამა დასრულდეს.
car = []

while True:
    print('\n==== CAR MENU ====')
    print('1. add car')
    print('2. view all car')
    print('3. delete car')
    print('4. sell car')
    print('5. view strongest car')
    print('6. view most expensive car')
    print('7. view price total car')
    print('8. Exit')

    choice = input('choose: ')

    if choice == '1':
        print('\nadd car: ')

        car_name = input('enter car name: ')
        brand = input('enter car brend: ')
        year = int(input('enter car year: '))
        horse_power = int(input('enter car horse power: '))
        price = int(input('enter car price: '))

        car.append([car_name, brand, year, horse_power, price])

        print('car added successfuly!!')

    elif choice == '2':
        if len(car) == 0:
            print('no car!!')
        else:
            for i in range(len(car)):
                print(f'{i + 1}. car name - {car[i][0]} | car brend - {car[i][1]} | car year - {car[i][2]} | car horse power - {car[i][3]} | car price - {car[i][4]}')
    
    elif choice == '3':
        print('\ndelete car: ')
        for i in range(len(car)):
            print(f'{i}. car name - {car[i][0]} | car brend - {car[i][1]} | car year - {car[i][2]} |car horse power - {car[i][3]} | car price - {car[i][4]}')

        delete_car = int(input('enter car index to delete: '))

        if 0 <= delete_car < len(car):
            r = car[delete_car]
            car.remove(r)
            print('car removed successfuly!')
        else:
            print('wrong index!')
    
    elif choice == '4':
        print('\nsell car: ')
        for i in range(len(car)):
            print(f'{i}. car name - {car[i][0]} | car brend - {car[i][1]} | car year - {car[i][2]} |car horse power - {car[i][3]} | car price - {car[i][4]}')

            sell_car = int(input('enter car index to sell: '))

            if 0 <= sell_car < len(car):
                r = car[sell_car]
                car.remove(r)
                print('car sold successfuly!')
            else:
                print('wrong index!')

    elif choice == '5':
        strongest = car[0]
        for i in car:
            if i[3] > strongest[3]:
                strongest = i
                
            print('\n==== STRONGEST CAR ====')
            print('car name - ', strongest[0])
            print('car brand - ', strongest[1])
            print('car year - ', strongest[2])
            print('car horse power - ', strongest[3])
            print('car price - ', strongest[4])
    
    elif choice == '6':
        expensive = car[0]
        for i in car:
            if i[4] > expensive[4]:
                expensive = i
                
            print('\n==== EXPENSIVE CAR ====')
            print('car name - ', expensive[0])
            print('car brand - ', expensive[1])
            print('car year - ', expensive[2])
            print('car horse power - ', expensive[3])
            print('car price - ', expensive[4])
    
    elif choice == '7':
        total = 0
        for i in car:
            i[4] += total
        print(f'total is {total} GEL')
    
    elif choice == '8':
        print('Goodbye!')
        break

    else:
        print('wrong choice!')