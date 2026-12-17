print("Do you want to go to the store or the dark alley")
if input() == "store":
    print("Do you want to buy a bag of chips or a soda")
    if input() == "chips" or input() == "Chips":
        print("Do you want to give your chips to the orphan outside?")
        if input() == "yes" or input() == "Yes":
            print("The orphan skips with glee to the orphanage where he and his friends celebrate with this feast")
        else:
            print("The orphan is sad and hungry")
    else:
        print("Do you want to give your ice cold drpepper to the orphan outside?")
        if input() == "yes" or input() == "Yes":
            print(
                "The orphan skips with glee with his sweet DrPepper, you now feel sad that he gave up that sweet sweet DrPepper")
        else:
            print("The orphan is sad and thirsty")
    if input() == "dark alley" or input() == "Dark alley":
        print("You see a green tube; do you crawl through it?")
        if input() == "yes" or input() == "Yes":
            print("You go though and see a world with a bunch of mushrooms and an Italian plumber.")
            print("Do you greet him or call him short?")
            if input() == "greet him" or input() == "Greet him":
