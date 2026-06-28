# 4. მომხმარებელი წერს სიტყვებს: შეინახე ლისტში და exit - ზე გაჩერდეს, იპოვე ყველაზე გრძელი სიტყვა.

lst = []

while True:
    guest = input('შეიყვანე სიტყვები და გასაჩერებლად exit დაწერე: ')
    if guest == 'exit':
        break
    lst.append(guest)

longest = ''

for i in lst:
    if len(i) > len(longest):
        longest = i

print('ყველაზე გრძელი სიტყვაა: ', longest)
