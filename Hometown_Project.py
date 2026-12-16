Answer1 = input("It's Monday, a school day. Your alarm starts to ring. Do you wake up? [yes] or [no]? ").lower().strip()
if Answer1 == "yes":
    Answer2 = input("You get dressed and walk down the stairs. Your cat is waiting for a lap, but breakfast is ready. Do you [sit], or [eat]? ").lower().strip()
    if Answer2 == "sit":
        Answer9 = input("You sit with the cat and the cat purrs. You are very happy.  But the clock strikes 7. Almost time to go. Do you [eat] breakfast, or continue to [sit]? ").lower().strip()
        if Answer9 == "eat":
            print("You finish your food and make it to the bus just in time. You have a great day.")
        if Answer9 == "sit":
            print("You don't eat breakfast and are hungry the whole day, but the cat is happy.")
    if Answer2 == "eat":
        print("You finish your food and make it to the bus with plenty of time.")
if Answer1 == "no":
    Answer3 = input("You keep sleeping, but your alarm clock rings again. Go downstairs? [yes] or [no]? ").lower().strip()
    if Answer3 == "yes":
        Answer4 = input("You get dressed and walk down the stairs. Your cat is waiting for a lap, but breakfast is ready, though growing colder each second. What do you do? [sit] or [eat] breakfast? ").lower().strip()
        if Answer4 == "sit":
            print("You sit on the cat's lap, but it's mad at you for not being there earlier and rips out your throat. You die.")
        if Answer4 == "eat":
            print("You finish your food and make it to the bus with barely enough time.")
    if Answer3 =="no":
        Answer5 = input("You fall back into blissful sleep, but soon, you feel a hand nudging you. Wake up? [yes] or [no]? ").lower().strip()
        if Answer5 == "yes":
            print("You wake up and rush to get dressed. As you scarf down your food, you start choking and then die.")
        if Answer5 == "no":
            print("Dad has been waiting for a while now and is pissed. He goes to his room and grabs a slipper and smacks you on the nose. You go to the hospital and don't go to school.")
