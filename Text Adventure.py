print("Your going to school")
name = input("What is your name?")
print("Hello", name)
first_choice = input("Do you take the bus or carpool").lower().strip()
if first_choice == "bus":
    print("You walked slowly and missed the bus.")
else:
    print("The person driving the carpool woke up sick and didn't tell you.")
second_choice = input("What do you do now? Walk to school or call your parents for a ride?").lower().strip()
if second_choice == "walk":
    print("You walk to school.")
    third_choice = input("Wait for the crosswalk light or j-walk?").lower().strip()
    if third_choice == "j-walk":
        print("You get hit by a car and die.")
    else:
        print("You get to school late")
else:
    print("Your mom can't pick you up.")
    fourth_choice = input("What do you do? Skip school or get picked up by your dad?").lower().strip()
    if fourth_choice == "skip school":
        print("You grind GTA 6 all day")
    else:
        print("You get to school on time")
