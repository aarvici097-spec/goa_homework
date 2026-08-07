# შექმენი პროგრამა, სადაც მომხმარებელს შეეძლება:
# 1. კომპიუტერის დამატება
# მომხმარებელმა უნდა შეიყვანოს:
# Computer Name
# Brand
# CPU Cores
# RAM (GB)
# Price
# დამატების შემდეგ კომპიუტერის სტატუსი ავტომატურად იყოს:
# Available
# 2. ყველა კომპიუტერის ნახვა
# პროგრამამ უნდა აჩვენოს ყველა დამატებული კომპიუტერი:
# მაგალითად:
# Name: Gaming PC
# Brand: Asus
# CPU: 8 cores
# RAM: 16 GB
# Price: 2500 GEL
# Status: Available
# 3. კომპიუტერის გაყიდვა
# მომხმარებელმა უნდა შეიყვანოს კომპიუტერის სახელი.
# თუ მოიძებნა:
# სტატუსი შეიცვალოს:
# Sold
# თუ არ არსებობს დაბეჭდოს:
# Computer not found
# 4. ყველაზე ძლიერი კომპიუტერის ნახვა
# პროგრამამ იპოვოს კომპიუტერი, რომელსაც ყველაზე მეტი CPU Core აქვს.
# 5. ყველაზე ძვირიანი კომპიუტერის ნახვა
# იპოვოს ყველაზე მაღალი ფასის მქონე კომპიუტერი.
# 6. ყველა კომპიუტერის საერთო RAM
# გამოთვალოს ჯამში რამდენი RAM აქვს ყველა კომპიუტერს ერთად.
# მაგ:
# Total RAM: 64 GB
# 7. გამოსვლა
# პროგრამა დასრულდეს.

server = []

while True:
    print('\n==== MENU ====')
    print('1. add computer')
    print('2. view all computer')
    print('3. sell computer')
    print('4. view strongest computer')
    print('5. view most expensive computer')
    print('6. computer common RAM')
    print('7. Exit')

    choice = input('choose: ')

    if choice == '1':
        computer_name = input('computer name: ')
        computer_brand = input('computer brand: ')
        computer_CPU = int(input('computer CPU Cores: '))
        computer_RAM = int(input('computer RAM: '))
        computer_price = int(input('computer price: '))
        
        server.append([computer_name, computer_brand, computer_CPU, computer_RAM, computer_price])
        print('Computer added')
    
    elif choice == '2':
        print('\ncomputers: ')
        for i in server:
            print(i)
    
    elif choice == '3':
        f = False

        computer_sell = input('enter computer name: ')

        if computer_sell in server:
            s = server[computer_sell]
            server.remove(s)
            print('computer sold successfuly!')
        else:
            print('computer not found')
        
    elif choice == '4':
        print('\nstongest computer: ')
        strongest = server[0]

        for i in server:
            if i[2] > strongest[2]:
                strongest = i
            
        print('\n---STRONGEST COMPUTER---')
        print('server name: ', strongest[0])
        print('server brand: ', strongest[1])
        print('server CPU: ', strongest[2])
        print('server RAM: ', strongest[3])
        print('server price: ', strongest[4])

    elif choice == '5':
        print('\nmost expensive computer: ')
        exp = server[0]

        for i in server:
            if i[4] > exp[4]:
                exp = i

        print('\n---MOST EXPENSIVE COMPUTER---')
        print('server name: ', exp[0])
        print('server brand: ', exp[1])
        print('server CPU: ', exp[2])
        print('server RAM: ', exp[3])
        print('server price: ', exp[4])
    
    elif choice == '6':
        print('common RAM: ')
        total = 0

        for i in server:
            i[3] += total
        print(total, 'common RAM')

    elif choice == '7':
        print('goodbye')
        break