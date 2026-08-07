# შექმენი Python პროგრამა, რომელიც იმუშავებს როგორც სპორტდარბაზის სისტემა.

# მომხმარებელს უნდა შეეძლოს:
# აბონემენტის დამატება
# ყველა აბონემენტის ნახვა
# ბალანსის შევსება
# ბალანსის ნახვა
# აბონემენტის ყიდვა
# აბონემენტის წაშლა
# ყველაზე ძვირიანი აბონემენტის ნახვა
# ყველაზე იაფი აბონემენტის ნახვა
# გაყიდული აბონემენტების რაოდენობის ნახვა
# მთლიანი შემოსავლის ნახვა
# გამოსვლა
# თითოეული აბონემენტი ინახავს:
# [name, price, available, sold]

subscriptions = []
balance = 0
income = 0

while True:
    print('\n==== GYM ====')
    print("1. Add subscription")
    print("2. Show subscriptions")
    print("3. Add balance")
    print("4. Show balance")
    print("5. Buy subscription")
    print("6. Delete subscription")
    print("7. Most expensive")
    print("8. Cheapest")
    print("9. Total sold")
    print("10. Total income")
    print("11. Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        price = int(input("Price: "))
        available = int(input("Available: "))
        subscriptions.append([name, price, available, 0])

    elif choice == "2":
        for i in subscriptions:
            print(i)

    elif choice == "3":
        money = int(input("Money: "))
        balance += money

    elif choice == "4":
        print("Balance:", balance)

    elif choice == "5":
        name = input("Subscription name: ")

        for i in subscriptions:
            if i[0] == name:
                if i[2] > 0 and balance >= sub[1]:
                    balance -= i[1]
                    i[2] -= 1
                    i[3] += 1
                    income += i[1]
                    print("Bought!")
                else:
                    print("Can't buy.")
                break

    elif choice == "6":
        name = input("Delete: ")

        for i in subscriptions:
            if i[0] == name:
                subscriptions.remove(i)
                print("Deleted.")
                break

    elif choice == "7":
        if len(subscriptions) > 0:
            expensive = subscriptions[0]

            for i in subscriptions:
                if i[1] > expensive[1]:
                    expensive = i

            print(expensive)
        else:
            print("No subscriptions.")

    elif choice == "8":
        if len(subscriptions) > 0:
            cheap = subscriptions[0]

            for c in subscriptions:
                if c[1] < cheap[1]:
                    cheap = c

            print(cheap)
        else:
            print("No subscriptions.")

    elif choice == "9":
        sold = 0

        for i in subscriptions:
            sold += i[3]

        print("Sold:", sold)

    elif choice == "10":
        print("Income:", income)

    elif choice == "11":
        print("Goodbye!")
        break

    else:
        print("Wrong choice.")