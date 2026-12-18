
print("")
print("You are on a sailing dingy in high winds. There is a gust coming from the north, and your port is to the south.")
print("Would you like to [tighten the mainsail] or [let it out]?")
decision_1 = input(":").lower()
print("")
if decision_1 == "tighten the mainsail":
    print("Your boat capsizes from the high winds. A nearby safety boat is coming to assist.")
    print("Would you like to [swim to them], or [right your capsize]?")
    decision_2a = input(":").lower()
    print("")
    if decision_2a == "right your capsize":
        print("You successfully right your capsize, and get the boat back in good shape. The wind has lulled, and you could sail in.")
        print("Would you like to [sail in] or [get a tow] from the safety boat?")
        decision_3a = input(":").lower()
        print("")
        if decision_3a == "get a tow":
            print("You get a tow and soon arrive safely back at shore.")
        else:
            print("While sailing in, the wind unexpectedly gusts again, resulting in another capsize. This time you are not so lucky.")
    else:
        print("You swim towards the safety boat, but they wave you back towards the capsized dingy.")
        print("Would you like to [keep swimming] or [go back to the dingy]?")
        decision_3b = input(":").lower()
        print("")
        if decision_3b == "go back to the dingy":
            print("You swim back to the dingy, where the safety boat helps you right the capsize. Afterwards they simply tow you back to the dock.")
        else:
            print("You keep swimming towards the safety boat, however they have a good head of a steam, and an inconsistent motor. They are unable to slow down in time.")
else:
    print("You ease the mainsail in anticipation of the incoming gust. After it passes you keep your course. There is another gust incoming, this time from the west.")
    print("Would you like to [adjust the main in], or [leave it out]?")
    decision_2b = input(":").lower()
    print("")
    if decision_2b == "adjust the main in":
        print("You perfectly adjust the mainsail such that you are able to sail back into port.")
    else:
        print("You loose all your speed, and end up just getting a tow back from a nearby safety boat.")
#