# 1)დაწერე ფუნქცია, რომელიც ეკრანზე დაბეჭდავს ტექსტს:
# „მე ვსწავლობ პროგრამირებას“.

def saxeli(study):
    return study
print(saxeli('მე ვსწავლობ პროგრსამირებას'))


# 2)დაწერე ფუნქცია სახელით hello, რომელიც ეკრანზე დაბეჭდავს „Hello World“.

def hello(world):
    return world
print(hello('Hello world'))

# 3)დაწერე ფუნქცია, რომელიც მიიღებს სახელს და დაბეჭდავს ტექსტს:
# „გამარჯობა“ და შემდეგ მომხმარებლის სახელს.

def name(name):
    return f'გამარჯობა {name}'
print(name("სანდრო"))

# 4)დაწერე ფუნქცია, რომელიც მიიღებს ორ რიცხვს და დაბეჭდავს მათ ჯამს.

def jami(a, b):
    return a + b
print(jami(13, 7))

# 5)დაწერე ფუნქცია, რომელიც მიიღებს ერთ რიცხვს და შეამოწმებს არის თუ არა ეს რიცხვი ლუწი.

def odd_even(test):
    if test % 2 == 0:
        return 'luwi'
    return 'kenti'
print(odd_even(9))
print(odd_even(4))
print(odd_even(3))

# 6)დაწერე ფუნქცია, რომელიც მიიღებს სამ რიცხვს და დაბეჭდავს მათ შორის ყველაზე დიდს

def romelia_meti(a, b, c):
    if a > b or c:
        return f'{a} metia'
    elif b > a or c:
        return f'{b} metia'
    return f'{c} metia'
print(romelia_meti(2, 5, 18))
