broadsword_has = "no"
poison_has = "no"
nothing_has = "no"


print("You have been tasked with defeating the dragon at the top of the mountain. Time to gear up.")
print("It's time. What do you take to be ready for your adventure? The [broadsword], , the [poison], or [nothing]?")
userAnswer = input()
if userAnswer == "broadsword":
    broadsword_has = "yes"
if userAnswer == "poison":
    poison_has = "yes"
if userAnswer == "nothing":
    nothing_has = "yes"


print("Are you ready to leave? [yes] or [no]?")
userDecision = input()
if userDecision == "yes":
    if nothing_has == "yes":
        print("You get eaten by a griffin. life is hard when you have nothing to your name.")

    if nothing_has == "no":
        print ("you step out into the forest. Do you take the [mountainous] or [coastal route?]")
        userChoice = input()
        if userChoice == "coastal":
            print("You walk to the coast, the lapping of the waves covering up the crunching of the sand beneath your feet.")
                #fight a sea serpent
                #be unable to reach the dragon but the coastal people are relieved to be rid of the sea serpent
            if userChoice == "mountainous":
                print("As you begin your arduous trek up the spikey mountains, a low growl sounds from behind you. Wolves spring from the woods below you.")
                print("Do you [fight] them or [run]?")
                userFlee = input()
                if userFlee == "fight":
                    if nothing_has == "no":
                        print("The sight of you frightens the pack. You find yourself able to scare them off successfully.")
                        print("With the pack defeated, you turn you attention to that dragon. It chuffs menacingly, smoke curling from its nostrils.")
                        print("Do you [attack] or [hesitate]?")
                        userGo = input():
                        if userGo == "attack":
                            if poison_has == "yes":
                                print("As the dragon roars, mouth agape, flames within, your fingers fumble to the bottle of poison.")
                                print("In but a moment, you throw the bottle into its agape mouth. You hear the distinct crunch of the bottle being crushed, and soon after the hisses of pain.")
                                print("The poison melts through the dragons flesh, and you watch as it falls before you without even the need for a b")
                            if broadsword_has == "yes":
                                print("You unsheath the blade from it's leather sheath")





                    if nothing_has == "yes":
                        print("The pack, able to sense a weakness in you, lunges up the cliffs, ripping you to shreds and leaving the dragon to continue to terrorize villagers.")
                if userFlee == "run":

if userDecision == "no":

    print("It's time. What do you take to be ready for your adventure? The [broadsword], or the [poison]?")
    userAnswer = input()
    if userAnswer == "broadsword":
        broadsword_has = "yes"
    if userAnswer == "poison":
        poison_has = "yes"


