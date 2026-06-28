# 2. შემქენ პროგრამა სადაც არის საჭმელების სია და ფასები.
#    მომხმარებელმა უნდა შეიყვანოს საჭმლის სახელი და პროგრამამ აჩვენოს ფასი.

foods = ['borshi', 'kartofili', 'supi', 'grechexa']
prices = [10, 8, 5, 4]

guest = input('enter food name: ')

if guest in foods:
    index = foods.index(guest)
    print(prices[index], '-', 'GEL')
else:
    print('food not found')