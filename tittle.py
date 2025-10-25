# name=input("enter your name:")
# if name==(""):
#     print("invalid")
# else:
#     print("hello",name)


# i=input("enter your namer ")
# while i=="":
#     print("you didn't enter your name")
#     i=input("enter your name")
# print("hello",i)

# while True:
#  age=int(input("enter your age"))
# if age<0:
#     print("invalid")
# else:
#    print("valid",age)

# i=input("enter your age")
# while i<="0":
#     print("invalid")
#     i=input("enter your age")
# print("your age",i)

# food=input("enter your fav food")
# while not food =="q":
#     print("invalid")
#     food=input("enter your fav food")
# print("bye")



# i=int(input("your number:"))
# into = 1
# while i>0:
#     into=into*i
#     i=i-1
# print("factorial",into)

print("🌟 Welcome to Daily Calorie & Fitness Tracker 🌟")
print("---------------------------------------------------------")

name = input("Enter your name: ")
print("Hello", name, "! Let's begin your healthy journey 💪")

limit = int(input("Enter your daily calorie limit: "))

print("\nNow enter details of your meals:")

b_name = input("Enter breakfast item: ")
b_cal = int(input("Enter calories in breakfast: "))

l_name = input("Enter lunch item: ")
l_cal = int(input("Enter calories in lunch: "))

d_name = input("Enter dinner item: ")
d_cal = int(input("Enter calories in dinner: "))

total = b_cal + l_cal + d_cal

print("\n--------------------------------------------")
print(" DAILY MEAL SUMMARY ")
print("--------------------------------------------")
print("Meal Type      | Food Item       | Calories")
print("--------------------------------------------")
print("Breakfast      |", b_name, " "*(15-len(b_name)), "|", b_cal)
print("Lunch          |", l_name, " "*(15-len(l_name)), "|", l_cal)
print("Dinner         |", d_name, " "*(15-len(d_name)), "|", d_cal)
print("--------------------------------------------")
print("Total Calories :", total)
print("--------------------------------------------")

if total > limit:
    print("⚠ You have crossed your calorie limit!")
else:
    print("🎉 You are within your calorie limit!")

ans = input("\nDid you do any exercise today? (yes/no): ").lower()
if ans == "yes":
    burn = int(input("Enter calories burned: "))
    net = total - burn
    print("Net calories after exercise:", net)
    if net < limit:
        print("🏃 Great! You balanced your calories well!")
    else:
        print(" Try to burn a bit more next time!")
else:
    print("No problem! Keep it up for tomorrow!")

print("\n✅ Report saved successfully!")
print("Goodbye", name, "! Stay healthy and happy ")