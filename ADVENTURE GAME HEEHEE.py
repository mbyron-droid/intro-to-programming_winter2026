keys = 0
death = 0

print(" █     █░▓█████  ██▓     ▄████▄   ▒█████   ███▄ ▄███▓▓█████ ")
print("▓█░ █ ░█░▓█   ▀ ▓██▒    ▒██▀ ▀█  ▒██▒  ██▒▓██▒▀█▀ ██▒▓█   ▀ ")
print("▒█░ █ ░█ ▒███   ▒██░    ▒▓█    ▄ ▒██░  ██▒▓██    ▓██░▒███   ")
print("░█░ █ ░█ ▒▓█  ▄ ▒██░    ▒▓▓▄ ▄██▒▒██   ██░▒██    ▒██ ▒▓█  ▄ ")
print("░░██▒██▓ ░▒████▒░██████▒▒ ▓███▀ ░░ ████▓▒░▒██▒   ░██▒░▒████▒")
print("░ ▓░▒ ▒  ░░ ▒░ ░░ ▒░▓  ░░ ░▒ ▒  ░░ ▒░▒░▒░ ░ ▒░   ░  ░░░ ▒░ ░")
print("  ▒ ░ ░   ░ ░  ░░ ░ ▒  ░  ░  ▒     ░ ▒ ▒░ ░  ░      ░ ░ ░  ░")
print("  ░   ░     ░     ░ ░   ░        ░ ░ ░ ▒  ░      ░      ░   ")
print("    ░       ░  ░    ░  ░░ ░          ░ ░         ░      ░  ░")
print("                        ░                                   ")
print("")

print("Welcome to the dungeon!")
print("pls press enter at every stop in the program.")
print("")
left_or_right1 = input("As you enter you can either go {left} or {right} What do you chose?").lower().strip()
if left_or_right1 == "left":
    print("there is a sphynx in front of you blocking the way! she says: ")
    riddle = input("What has to be broken before you can use it?").lower()
    if riddle == "egg" or riddle == "a egg" or riddle == "an egg" or riddle == "the egg" or riddle == "eggs":
        print("the sphynx congratulates you on your cunning! and she moves out of the way.")
        keys += 1
        print("You got a key!")
    else:
        print("you got the riddle wrong...")
        print("the sphynx lunges at you and rips your frail body in half.")
        death = 1
else:
    print("you decided to go right!")
    input("")
    print("you enter a dark maze... do you {wander blindly} through the maze or {hug the wall} as you go through?")
    maze_decision = input("").lower()
    if maze_decision == "wander blindly" or maze_decision == "wander":
        print("you get lost in the dark damp maze. you slowly starve to death.")
        death = 1
    else:
        print("you hugged the wall and came to the end of the maze!")
        input("")
        print("you found a key while you were in the maze as well!")
        keys += 1
        input("")

if death == 0:
    print("")
    print("          .-~~~~~-.")
    print("       .-'  .---.  '-.")
    print("      /   .'     '.   \\          _____  _____")
    print("     |   /   .-.   \\   |________|     ||     |____________________________________")
    print("     |  |   ( * )   |  |========|=====||=====|====================================|")
    print("     |   \\   '-'   /   |--------|-----||-----|-----------------------.            |")
    print("      \\   '.     .'   /         |_____||_____|                       |  .-.  .-.  |")
    print("       '-.  '---'  .-'                                               |  | |  | |  |")
    print("          '-~~~~~-'                                                  |__| |__| |__|")


#NEXT LEVEL!!
if death == 0:
    left_or_right2 = input("as you enter the next room you see a drain in the floor. do you {go down the drain} or {keep going} straight?").lower()
    if left_or_right2 == "down" or left_or_right2 == "drain" or left_or_right2 == "go down the drain" or left_or_right2 == "go down" or left_or_right2 == "go down drain":
        print("you go down the drain...")
    else:
        print("you go down the hallway...")
    input("")
    print("As you go down, you hear something. There is a monster behind you! You also see water in front of you! do you {jump} in or {wait} for the monster?")
    water_or_monster = input("").lower()
    if water_or_monster == "jump" or water_or_monster == "jump in" or water_or_monster == "jump in the water":
        print("you dive in and see a underwater tunnel to swim through! as you go through you can see a key in the tunnel.")
        keys += 1
        print("")
        print("          .-~~~~~-.")
        print("       .-'  .---.  '-.")
        print("      /   .'     '.   \\          _____  _____")
        print("     |   /   .-.   \\   |________|     ||     |____________________________________")
        print("     |  |   ( * )   |  |========|=====||=====|====================================|")
        print("     |   \\   '-'   /   |--------|-----||-----|-----------------------.            |")
        print("      \\   '.     .'   /         |_____||_____|                       |  .-.  .-.  |")
        print("       '-.  '---'  .-'                                               |  | |  | |  |")
        print("          '-~~~~~-'                                                  |__| |__| |__|")

    else:
        print("you dont trust the water. you wait for the monster to catch up. As you get eaten alive by the monster your life flashes before your eyes.")
        death = 1
    input("")
    print("as you come out of the water you can see a ornately carved metal gate barring your path. there is no way forward. this is it.")


if keys > 1 and death == 0:
    input("")
    print("there are two locks in the door though... YOUR KEYS! You can use those to open the door!")
    print("the door slowly opens with the keys and you continue on through the dungeon...")

if death == 1:
    input("")
    print("unfortunately you were not able to complete the maze.")
    input("")
    print('you will get em next time!')

input("")
print("")
print("")
print("")
print("▄▄▄█████▓ ██░ ██ ▓█████    ▓█████  ███▄    █ ▓█████▄     ")
print("▓  ██▒ ▓▒▓██░ ██▒▓█   ▀    ▓█   ▀  ██ ▀█   █ ▒██▀ ██▌    ")
print("▒ ▓██░ ▒░▒██▀▀██░▒███      ▒███   ▓██  ▀█ ██▒░██   █▌    ")
print("░ ▓██▓ ░ ░▓█ ░██ ▒▓█  ▄    ▒▓█  ▄ ▓██▒  ▐▌██▒░▓█▄   ▌    ")
print("  ▒██▒ ░ ░▓█▒░██▓░▒████▒   ░▒████▒▒██░   ▓██░░▒████▓  ██▓")
print("  ▒ ░░    ▒ ░░▒░▒░░ ▒░ ░   ░░ ▒░ ░░ ▒░   ▒ ▒  ▒▒▓  ▒  ▒▓▒")
print("    ░     ▒ ░▒░ ░ ░ ░  ░    ░ ░  ░░ ░░   ░ ▒░ ░ ▒  ▒  ░▒ ")
print("  ░       ░  ░░ ░   ░         ░      ░   ░ ░  ░ ░  ░  ░  ")
print("          ░  ░  ░   ░  ░      ░  ░         ░    ░      ░ ")
print("                                              ░        ░ ")