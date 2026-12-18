
move_list = ["go", "move", "enter", "run"]
direction_list = ["up", "down", "left", "right", "forward", "backward", "back"]
pickup_list = ["get", "acquire", "pick", "grab"]
location_list = ["stairs", "hallway", "hall", "door"]
object_list = ["sword", "torch", "gold", "artifact", "door", "puzzle", "chest"]
action_list = ["interact", "attack", "stab", "open", "solve"]
enemy_list = ["goblin", "ork", "uruk", "enemy"]
verb_list = [move_list, pickup_list, action_list]
noun_list = [location_list, object_list, direction_list, enemy_list]

print("")
print("What would you like to do")
player_input = input("").lower().split()
print("")

def function_interpreter():
    list_counter = -1
    for i in range(3):
        list_counter += 1
        if any(word in player_input for word in verb_list[list_counter]):
            print(verb_list[list_counter])
            break


#
function_interpreter()

#input either "{word in move words list} up the stairs" or "{word in pickup list} the sword" for testing purposes