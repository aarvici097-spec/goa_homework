#ლოგიკური ოპერატორები არის or და and და ისინი 

print(True and True or False or True and True and False)
#ისინი გამოიყენება მაშინ როცა გვინდა რამდენიმე პირობის ერთად შემოწმება და ისინი True და False-ს აბრუნებენ.

name = input("Enter your name: ")

#2.
age = int(input("Enter your age: "))

print(name == "John" and age == 25)

#3.
a = int(input("შეიყვანეთ პირველი რიცხვი: "))
b = int(input("შეიყვანეთ მეორე რიცხვი: "))
c = int(input("შეიყვანეთ მესამე რიცხვი: "))

sum_numbers = a + b + c

average = sum_numbers / 3

print("საშუალო არითმეტიკული არის:", average)