print("How many mililitres you drank in last 24 hours?")
water = float(input())
print("What is your weight?")
mass = float(input())
hydration = (water * 0.35) / mass

if hydration < 0.50:
    print("Oh no, you are very dehydrated! You really want to drink a cup of water!")
elif 0.50 <= hydration < 0.75:
    print("Oh no, you are quite dehydrated :( It's best to drink a cup of water!")
elif 0.75 <= hydration < 0.90:
    print("You are fairly hydrated! It's still would be nice to drink a glass of water. ;)")
elif 0.90 <= hydration <= 1:
    print("Your water level is awesome! Keep it up to be healthy.")
elif 1 < hydration < 1.25:
    print("Your hydration level is a bit high! It's best to not drink water for a bit.")
elif 1.25 <= hydration < 1.75:
    print("You drink too much water! For your safety, you should stop!!!")
elif hydration >= 1.75:
    print("Oh my! You drank wayyyy too much water!")
else:
    print("Error")

print("Do you want to see your water level? Y/N")

answer = input()

if answer.upper() == "Y":
    print("Your water level is", hydration, "percent")
elif answer.upper() == "N":
    print("Okey")
else:
    print("Answer not understood")