# ) ჩამოწერე ყველა ლოგიკური ოპერატორი და განმარტეთ თითოეული მათგანის მუშაობის პრინციპი

# ჩვენ გვაქვს ორი ლოგიკიური ოპერატორი or და and-ი. or-ის შემთხვევაში თუ რომელიმე შედარების
#ოპერატორი ჭეშმარიტი არის იგი ტერმინალში True-ს გამოიტანს ხოლო and-ის შემთხვევაში თუ 1 მცდარი იყო იგი ტერრმინალში False-ს გამოტანს

#2.

# • False or True and True and False

# • True and False or False or True

print((True or True and False or True) or (False and True or False or True))

# 1) Fales 2) True 3) True

# 5.
print(3 > 1 or 2 > 12938476)
print(8 > 55 or 2 > 45)
print(99 < 3 or 123 > 12)

print(99 < 3 and 123 > 12)
print(99 < 3 and 123 > 12)
print(99 < 3 and 123 > 12)

#6.

my_num = int(input('შეიყვანე შენი რიცხვი: '))
num = 5

print(my_num > num)

# 7.

my_name = 'sandro'
name = input('გამოიცანი ჩემი სახელი..: ')

print(name == my_name)

# 8.

client = int(input('შეიყვანეთ თქვენი ასაკი: '))
age_control = 18

print(client >= age_control)