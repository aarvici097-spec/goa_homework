# 6. შექმენი პროგრამა, რომელიც მართავს ლისტს

# მენიუ:

# 1 - დამატება
# 2 - წაშლა
# 3 - ნახვა
# 4 - ძებნა
# 5 - სტატისტიკა
# 6 - გამოსვლა

# 1 - დამატება

# მომხმარებელი წერს რიცხვს
# ამატებ (append)

# 2 - წაშლა

# შეყავს რიცხვი
# თუ არის → remove
# თუ არა → "Not found"

# 3 - ნახვა

# დაბეჭდე ლისტი

# 4 - ძებნა

# შეყავს რიცხვი
# თუ არის → "Found"
# თუ არა → "Not found"

# 5 - სტატისტიკა

# დაბეჭდე:
# რაოდენობა (len)
# მინ (min)
# მაქს (max)

# 6 - გამოსვლა -- exit

# break

lst = []

while True:
    print('---Meniu---')
    print('---add---')
    print('---Remove---')
    print('---see---')
    print('---find---')
    print('---static---')
    print('---Exit---')

    guest = input('შეიყვანე რიცხვი თუ რაგინდა რომ მოხდეს: ')

    if guest == '1':
        guest2 = int(input('შეიყვანე რიცხვი დასამატებლად: '))
        lst.append(guest2)
    

    elif guest == '2':
        guest3 = int(input('შეიყვანე რიცხვი რომელიც გინდა ამოიშალოს: '))
        if guest3 not in lst:
            print('ეს ციფრი არმოიძებნა')
        else:
            lst.remove(guest3)
        
    elif guest == '3':
        print('ესაა შენი სია: ', lst)

    elif guest == '4':
        guest4 = int(input('შეიყვანე ციფრი მოსაძებნად: '))
        if guest4 in lst:
            print('Found!!')
        else:
            print('Not found!!')
    
    elif guest == '5':
        if len(lst) == 0:
            print('სია ცარიელია')
        else:
            print('სიის სიგრძე: ', len(lst))
            print('მაქსიმუმი: ', max(lst))
            print('მინიმუმი: ', min(lst)) 

    elif guest == '6':
        print('ნახვამდის!!')
        break