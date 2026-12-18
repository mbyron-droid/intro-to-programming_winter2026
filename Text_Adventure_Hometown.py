import time

Name = input("Hello traveller! What is your name?")
print(f"Very nice to meet you, {Name}!")
time.sleep(1.5)
print(f"Well {Name} there are two options from here")
time.sleep(2)
print("The road may be treacherous but there are great rewards")
time.sleep(2.5)
print("Or you may leave")
time.sleep(1.75)
travel_location = input(f"Now {Name} proceed or turn back which will you choose?").lower().strip()
if travel_location == "back" or "turnback" or "leave":
    print(f"Alright then good bye {Name}")
    print("'You Leave'")
elif travel_location == "Proceed":
    print("I wish you much luck traveller")
    time.sleep(1.5)
    print("(5 hours later...")
    time.sleep(1.5)
    Answer1 = input("You see a figure do you want to engage or leave").lower().strip()
    if Answer1 == "leave":
        print("You turn back around and go home")
    elif Answer1 == "engage":
        print("You yell 'Hey'")
        time.sleep(1)
        print("'The man looks back'")
        time.sleep(1)
        print("The man sees you and runs")
        time.sleep(1)
        Choice1 = input("Do you follow or stay?").lower().strip()
        if Choice1 == "stay":
            print("This is getting weird you decide to leave and full sprint away tripping and fainting")
        if Choice1 == "follow":
            time.sleep(1)
            print("You Break into a full sprint")
            time.sleep(1)
            print("You catch up to him")
            time.sleep(1)
            print("The man talks")
            time.sleep(1)
            print("'I am the guardian of the kingdom I have been guarding it for two hundred years and have the key if you wish I will take you there'")
            time.sleep(1)
            Trust = input("Do you trust him yes or no").lower().strip()
            if Trust == "no":
                time.sleep(1)
                print("You smack the man and run away")
            if Trust == "yes":
                time.sleep(1)
                print("I trust you take me there")
                print("You go to the kingdom")


