# 2. მომხმარებელი ამატებს რიცხვებს whil loop, stop - ზე გაჩერდეს, დათვალე რამდენი ლუწია და რამდენი კენტი რიცხვი.

even = 0
odd = 0

while True:
    guest = input('შეიყვანეთ რიცხვი და გასაჩერებლად დაწერეთ stop.: ')

    if guest == 'stop':
        break
    elif int(guest) % 2 == 0:
        even += 1
    elif int(guest) % 2 != 0:
        odd += 1
    else:
        print('wrong.')

print('ამდენი ლუწია: ', even)
print('ამდენი კენტია: ',odd)