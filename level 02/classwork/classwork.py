# 1) მომხმარებელს შემოატანინეთ სიმაღლე სანტიმეტრებში. ცალკე ცვლადში კი შეინახეთ თქვენი სიმაღლე. დაადგინეთ მომხმარებელი არის თუ არა თქვენზე მაღალი.

# 2) დეტალურად ახსენით თუ რატომ გამოიტანს მოცემული კოდი False-ს ტერმინალში:

# num1 = "21"
# num2 = 21
# print(num1 == num2)


# 3) გაიხსენეთ ყველა ნასწავლი მონაცემთა ტიპი და თითოეულისათვის შექმენით 5 ცვლადი
# 4) ახსენით რა არის ოპერატორი და რამდენი ტიპის ოპერატორი ისწავლეთ, მოიყვანეთ თითოეულისათვის რამე მაგალითი
# 5) დაწერეთ დღეს მიერ ნასწავლ შედარების ოპერატორებზე ხუთ ხუთი მაგალითი
# 6) ახსენით რა არის boolean და რომლებია მისი მნიშვნელობები
# 7) მომხმარებელს შემოატანინე ორი რიცხვი. შეამოწმე არის თუ არა პირველი რიცხვი მეტი მეორეზე

# 1.
my_height = int(input('შეიყვანე შენი სიმაღლე: '))
sxvisi_height = int(input('შეიყვანე შენი სიმაღლე: '))

print(my_height > sxvisi_height)

#2
# num1 = "21"
# num2 = 21
# print(num1 == num2)

# არშეილება ინტეჯერისადა სტრინგის შედარება ამიტომაც num1 და num2ის შედარება ვერ მოხდება ტერმინალში ხოლო გასწორებული ვერსია იქნება..
num1 = 21
num2 = 21
print(num1 == num2)

#3
dd = 2
#მეტობა
dd2 = 5
print(dd > dd2)
#ნაკლებობა
dd3 = 2
dd4 = 5
print(dd3 < dd4)
#არ უდრის
dd5 = 2
dd6 = 5
print(dd5 != dd6)
#ტოლია,უდრის
dd7 = 2
dd8 = 5
#მეტია ან ტოლია
print(dd7 == dd8)
dd9 = 2
dd10 = 5
print(dd9 >= dd10)
# ნაკლებია ან ტოლია
dd11 = 2
dd12 = 5
print(dd11 <= dd12)

# 4.
#ოპერატორი არის შედარების ტიპები (>,<,=,==,!=,<=,>=)

# 5.

dd = 2
dd2 = 5
print(dd > dd2)

dd3 = 2
dd4 = 5
print(dd3 < dd4)
print(dd3 > dd4)
print(dd3 <= dd4)
print(dd3 >= dd4)
print(dd3 != dd4)
print(dd3 == dd4)

dd5 = 2
dd6 = 5
print(dd5 < dd6)
print(dd5 > dd6)
print(dd5 <= dd6)
print(dd5 >= dd6)
print(dd5 != dd6)
print(dd5 == dd6)

dd7 = 2
dd8 = 5

print(dd7 < dd8)
print(dd7 > dd8)
print(dd7 <= dd8)
print(dd7 >= dd8)
print(dd7 != dd8)
print(dd7 == dd8)
dd9 = 2
dd10 = 5
print(dd9 > dd10)
print(dd9 < dd10)
print(dd9 <= dd10)
print(dd9 >= dd10)
print(dd9 != dd10)
print(dd9 == dd10)

dd11 = 2
dd12 = 5
print(dd11 < dd12)
print(dd11 > dd12)
print(dd11 <= dd12)
print(dd11 >= dd12)
print(dd11 != dd12)
print(dd11 == dd12)

#6.
#boolean-ი არის True და False ოპერატორები

# 7.
client1 = int(input('შეიყვანეთ ციფრი: '))
client2 = int(input('შეიყვანეთ ციფრი: '))

print(client1 > client2)
