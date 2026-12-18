User_late=False
House_keys=False

print("You open your eyes and hear the alarm blaring.")
print("Do you wake up or sleep for 20 more minutes?")
userMorning = input()

if userMorning == "sleep":
    print("You close your eyes and don't hear the alarm blaring.")
    print("You get shaken awake by your mom, and miss the bus.")
    User_late=True
    print("You make it to school")
    print("You finish class and look through you bag for food")
    print("Instead you find housekeys")
    print("Do you put them back or put it into your pocket?")
    userPocket = input()
    if userPocket == "pocket":
            print("You get to put it into your pocket")
            House_keys = True
    if userPocket == "put back":
            print("You leave it where it was")
    print("You hear the bells ringing to signal school has ended")
    print("You get on the bus for a safe trip home")
    print("As you are about to get off at your stop, you feel like you forgot something")
    print("Do you check or not?")
    userCheck = input()
    if userCheck == "yes":
        print("As you look around you realize there's nothing wrong, but as soon as you realize that the bus closes its door")
        if House_keys == False:
            print("You look in your bag and see a hole, you find the keys and put them in your pocket")
            House_keys = True
        print("You are forced to watch as you get farther and farther from your stop")
        print("As you get off at the next stop, you see an old lady have her purse taken")
        print("Do you chase the robber?")
        userRobber = input()
        if userRobber == "yes":
            print("You chase after the robber")
            print("The robber pulls out a gun and shoots you")
            print("YOU DIED")
        if userRobber =="no":
            print("You watch the robber go by and get run over by a car")
            print("Watch where you're walking")
            print("YOU DIED")


    if userCheck == "no":
        print("You ignore the weird feeling and get off the bus")
        print("As you're walking home you see someone following you")
        print("You start running home")
        print("As you near your home, you get out your bag for the key")
        if House_keys == True:
            print("You open the door and slam it shut")
            if User_late == True:
                print("You realize because you were late in the morning")
                print(", everyone is busy and not home")
                print("The stranger breaks through the window, and walks in with a baseball bat")
                print("They clobber you to death")
            if User_late == False:
                print("You yell at your mom to call the police")
                print("The stranger hears this and runs away")
                print("You did it")
                print("You survived one day of school")
                print("Now to do it all again tomorrow")
        if House_keys == False:
            print("You run to the door but realize you can't find the keys")
            print("You check your bag and find a hole in it")
            print("The stranger starts winding up")
            print("They hit you so hard you die.")
            print("YOU SUCK.")

if userMorning == "wake up":
    print("You leisurely go through your morning schedule, and find you have extra time.")
    print("You see a pair of housekeys on the table.")
    print("Do you take them or not?")
    userKeys = input()
    if userKeys == "yes":
        print("You walk ove to pick them up and slip.")
        print("You crack your head open and die.")


    if userKeys == "no":
        print("You walk away unbothered.")
        print("Do you eat breakfast or not?")
        userBreakfast = input()
        if userBreakfast == "breakfast":
            print("You eat breakfast and feel nice and full.")
            print("However you miss the bus.")
            User_late = True
            print("You make it to school")
            print("You finish class and look through you bag for food")
            print("Instead you find housekeys")
            print("Do you put them back or put it into your pocket?")
            userPocket = input()
            if userPocket == "pocket":
                print("You get to put it into your pocket")
                House_keys = True
            if userPocket == "put back":
                print("You leave it where it was")


        if userBreakfast == "no":
            print("You feel like your starving but make it to the bus on time.")
            print("On the bus you get offered a snack by your friend.")
            print("Do you take them or not?")
            userFood = input()
            if userFood == "yes":
                print("You take the food and die of poising")


            if userFood == "no":
                print("You make it to school")
                print("Do you go towards the left or the right parts of campus")
                userSchool = input()
                if userSchool == "left":
                    print("You get to class on time")

                if userSchool == "right":
                    print("You went the wrong way and got to class late")
                    User_late = True
                print("You finish class and look through you bag for food")
                print("Instead you find housekeys")
                print("Do you put them back or put it into your pocket?")
                userPocket = input()
                if userPocket == "pocket":
                        print("You get to put it into your pocket")
                        House_keys = True
                if userPocket == "put back":
                        print("You leave it where it was")
                print("You hear the bells ringing to signal school has ended")
                print("You get on the bus for a safe trip home")
                print("As you are about to get off at your stop, you feel like you forgot something")
                print("Do you check or not?")
                userCheck = input()
                if userCheck == "yes":
                    print("As you look around you realize nothing is wrong, but as soon as you realize that the bus closes its door")
                    print("You are forced to watch as you get farther and farther from your stop")
                    print("As you get off at the next stop, a stranger calls out to you")
                    print("They ask if you want to join a cult?")
                    userJoin = input()
                    if userJoin == "join cult":
                        print("The masked stranger drags you away")
                        print("You step into this room")
                        print("The man in front of you tells you to spill blood as an offering")
                        print("Do you do it?")
                        userOffer = input()
                        if userOffer == "yes":
                            print("As blood drips onto the floor")
                            print("Light blinds you until you wake up")
                            print("You wake up and get told you are the new cult leader do you accept?")
                            userCult = input()
                            if userCult == "yes":
                                print("You are the new cult leader")
                            if userCult == "no":
                                print("The cultist thinks you don't believe in the cult")
                                print("YOU DIED")
                    if userJoin == "no":
                        print("YOU DIED")
                        print("The stranger killed you with a knife he was hiding in his pocket")
                        print("If I were you I wouldn't have died, but that's just me I guess")

                if userCheck == "no":
                    print("You ignore the weird feeling and get off the bus")
                    print("As you're walking home you see someone following you")
                    print("You start running home")
                    print("As you near your home, you get out your bag for the key")
                    if House_keys == True:
                        print("You open the door and slam it shut")
                        if User_late == True:
                            print("You realize because you were late in the morning")
                            print(", everyone is busy and not home")
                            print("The stranger breaks through the window, and walks in with a baseball bat")
                            print("They clobber you to death")
                        if User_late== False:
                            print("You yell at your mom to call the police")
                            print("The stranger hears this and runs away")
                            print("You did it")
                            print("You survived one day of school")
                            print("Now to do it all again tomorrow")
                    if House_keys == False:
                        print("You run to the door but realize you can't find the keys")
                        print("You check your bag and find a hole in it")
                        print("The stranger starts winding up")
                        print("They hit you so hard you die")
                        print("YOU SUCK")