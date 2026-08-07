movies = []
balance = 150

def add_movie():   # ფილმების დამატება
    title = input('Movie title: ')
    price = int(input('Ticket price: '))
    seats = int(input('Available seats: '))
    
    movies.append([title,price,seats,0])
    
    print('Movie added!')
    
def show_movies():  # ყველა ფილმის ნახვა
    if len(movies) == 0:
        print('no movies!!')
    else:
        for i in movies:
            print(i)

def buy_ticket():   # ბილეთის ყიდვა
    global balance

    title = input('Movie title: ')
    
    for i in movies:
        if balance >= i[1]:
            if i[0] == title:
                
                if i[2] > 0:
                    i[2] -= 1
                    i[3] += 1
                    balance - i[1]
                    print('Ticket purchased!')
                else:
                    print('No seats available')
                
                return
        else:
            print('not enough money!')
    print('Movie not found!')

def refill_balance():
    global balance

    money = int(input('enter: '))
    balance += money
    print('balance refilled successfuly!')


def delete_movie():   # ფილმის წაშლა
    title = input('Movie title: ')
    
    for i in movies:
        if i[0] == title:
            movies.remove(i)
            print('Movie deleted!!')
            return
    print('Movie not found!!')

def expensive_movie():  # ყველა ძვირიანი ფილმის ნახვა
    if len(movies) == 0:
        print('No movies!!')
        return
    
    exp = movies[0]
    
    for i in movies:
        if i[1] > exp[1]:
            exp = i
    print(exp)


def cheap_movie():    # ყველაზე იაფი ფილმის პოვნა 
    if len(movies) == 0:
        print('No movies!!')
        return
    
    cheap = movies[0]
    
    for i in movies:
        if i[1] < cheap[1]:
            cheap = i
        
    print(cheap)
    
def total_tickets(): # გაყიდული ბილეთების რაოდენობის ნახვა
    total = 0
    
    for i in movies:
        total += i[3]
    
    print('Sold tickets: ',total)

def total_income(): # მთლიანი შემოსავლის ნახვა
    total = 0
    
    for i in movies:
        total += i[1] * i[3]
    
    print('Income: ', total)


while True:
    print('---- Cinema Ticket System ----')
    print('1 - Add Movie')
    print('2 - Show Movies')
    print('3 - Buy Ticket')
    print('4 - Delete Movie')
    print('5 - Expensive Movie')
    print('6 - Cheap Movie')
    print('7 - Total Tickets')
    print('8 - Total Income')
    print('9 - exit')
    
    choice = input('Choose: ')
    
    if choice == '1':
        add_movie()
    elif choice == '2':
        show_movies()
    elif choice == '3':
        buy_ticket()
    elif choice == '4':
        delete_movie()
    elif choice == '5':
        expensive_movie()
    elif choice == '6':
        cheap_movie()
    elif choice == '7':
        total_tickets()
    elif choice == '8':
        total_income()
    elif choice == '9':
        print('Goodbye!!')
        break
    else:
        print('wrong choice!!')









# ბალანსის ნახვა;
# ბალანსის შევსება;
# ბილეთის ყიდვა მხოლოდ მაშინ, თუ საკმარისი თანხა აქვს;
# ბილეთის ყიდვისას თანხა ავტომატურად ჩამოეჭრება.