#Entry
user_name = input("Enter your name: ")
print ("Hello",user_name)
user_answer= input("Are you ready to play Hometown Adventure? (y/n): ?") .lower().strip()

#Beginning
print (user_name, "You're trying to get some groceries. Will you be able to make it to the store?")
#LEVEL ONE
answer_1 = input("As you walk to the store you see a Pigeon. Do you (1) feed it? Or (2) keep walking?").strip()
if answer_1 == "1":
    print("You give it some bread, and the whole flock from around the town surrounds you.")
else:
    print("You walk into the store, you see an old lady trying to reach for a can of soup.")
    #LEVEL TWO. AND THERE'S TWO POSSIBLE DECISIONS.
    answer_3 = input("Do grab it for her, (1). or grab your food, (2)?").strip()
    if answer_3 == "1":
        print("You reach for the soup and the lady karate chops you and you pass out, you wake up in a Starbucks, you get your dinner there.")
        if answer_3 == "2":
            print("You grabbed your food and got back home. Congrats!")
if answer_1 == "1":
    answer_2 = input("You can either stay calm and in place (1). Or you can run for your life to the store. (2)").strip()
    if answer_2 == "1":
        print("You wait too long and get jumped by the pigeons who take your bread, cash, and respect. You walk home and cry while eating ice cream.")
        if answer_2 == "2":
            print("You made it to the store and got your dinner. However, the pigeons follow you around now. Well done!")