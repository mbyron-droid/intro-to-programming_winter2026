print("You wake up in the morning, an hour before you need to get to the bus stop, only ~5 min away. with the extra time, do you sleep in, or do you stay up? (sleep/stay )")
WakeUp = input().lower().strip()

if WakeUp == "sleep":
  print("you sleep in, but you wake up an hour after the bus leaves, and you are unable to get to school. you decide to continue sleeping in.")
if WakeUp == "stay":
    print("You stay up. But before you go your mom asks if you want breakfast. do you accept? (yes/no) ")
    Breakfast = input().lower().strip()
    if Breakfast == "no":
        print("After stay up so long, with no energy, you fall asleep at the breakfast table before you can leave the house")
    if Breakfast == "yes":
        print("Feeling energized, you make your way to the bus stop, but their are three different stations. A,B,C. which do you choose? (a/b/c) ")
    BusStop = input().lower().strip()
    if BusStop == "c":
        print("the bus is 1 station away, you run as fast as possible, but it leaves you just as you reach it.")
    if BusStop == "b":
        print("The bus pulls up at the other station, and leaves you behind with no way to get to school.")
    if BusStop == "a":
        print("The bus pulls up, and drives you and the rest of your classmates to school, arriving all on time. you win!")
    else:
        print("this bus stop dosent exist!")
else:
    print("you just sit in your bed for the rest of the day")