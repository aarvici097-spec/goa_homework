# 1. შექმენი ლისტი და შენი ვალდებულებაა, რომ:

# for ციკლით შეამოწმო:
# ყველა რიცხვი ლუწია თუ არა
# თუ ყველა ლუწია -- დაბეჭდე "All even"
# თუ ერთი მაინც კენტია -- "Not all even"

lst = [2,2,2,2,2,1,2,2]

all_even = True

for i in lst:
    if i % 2 != 0:
        all_even = False
        break

if all_even:
    print("All even")
else:
    print("Not all even")