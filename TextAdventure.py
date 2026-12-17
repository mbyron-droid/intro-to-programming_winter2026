print("Your at a family gathering, sitting alone in the living room, with the rest of the family in the kitchen, do you (1) join everyone in the kitchen or (2) stay where you are?")
userAnswer = input()

if userAnswer == "1":
    print("You sit there, bored for the rest of the gathering and wished you joined everyone")
if userAnswer == "2":
    print("You sit there, listening to the conversation, do you (1) join the conversation or (2) stay silent?")
    userDecision = input() .lower().strip()
    if userDecision == "2":
        print("You sit there, silent for the rest of the gathering and wished you joined the conversation")
    if userDecision == "1":
        input("You join the conversation, and are having a good time, your dad offers you food, do you (1) take the food or (2) say no")
    userDecision = input() .lower().strip()
    if userDecision == "2":
        print("Grandma asks you questions for the rest of the gathering and you never get a chance to eat")
    if userDecision == "1":
        print("You take the food and it's very good. You feel full but still want more food. Do you (1) get more food or (2) stop eating?")
    userDecision = input()
    if userDecision == "1":
        print("You eat to much and turn into a hotdog")
    if userDecision == "2":
        print("You talk more with your family, the day comes to a close, and you feel like you had a great time. Congratulations!")



