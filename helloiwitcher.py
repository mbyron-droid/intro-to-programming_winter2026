#######################################   PART 1    ########################################################
# Fix the code below so that it runs, without moving lines around, and just editing the lines available
print("You're at the casino, the only available table is blackjack. Would you like to [play], or [go home]?")
userAnswer = input()

if userAnswer == "go home":
    print("Good choice! Gambling is risky and can lose you lots of money.")
if userAnswer == "play":
    print("You see two tables, one has one open spot while the other has many. Do you go to the [empty] or [full table]?")
    userTable = input()
    if userTable == "empty":
        print("As you walk to the table, you realize that it is empty for a reason. The dealer gives you an intimidating look and you get scared and go home.")
    if userTable == "full table":
        print("As you join the table, everyone starts chanting 'All or nothing,' and go all in. Do you follow them and [go all in] or do you get up and [leave]?")
    userDecision = input()
    if userDecision == "leave":
        print("You turn around and go home. As you're walking down the street, you get a feeling of regret and wish you went all in.")
    if userDecision == "go all in":
        print("You go all in. You get a king and an 8. While you already have a high score, you worry that it may not be enough, do you [hit] or [stay]?")
        userGame = input()
        if userGame == "hit":
            print("You get a three and land on 21, it is enough to win and you leave the casino after making enough money to last a few more trips to the casino. Congratulations!")
        if userGame == "stay":
            print("An 18 is not enough to win, you walk away from the casino with no money. You feel regretful for not taking another card.")

#############################   PART 2   #########################################
# Answer these questions below, keep them as comments. Do not just give the final answer - EXPLAIN what the code is doing

# Question 1: Assume the code has been corrected and it runs properly.
    #
    # The user enters:
    # play
    #
    # Then enters:
    # full
    #
    # Then enters:
    # leave

# What will the program do? Explain how the if statements determine which parts of the code run.
# Your answer:
#they join a table, then go to the full table. then when they decide to go all in or leave they leave and the code ends.
####################################################################
# Question 2:
# Look at these three variables:
#
    # userAnswer = input()
    # userTable = input()
    # userDecision = input()
#
# Explain what information each variable stores and why the program needs three different variables instead of using userAnswer for everything.
# Your answer:
##for each decision it needs a seperate variable. answer is for the first one if they go in the casino or not, table is if they go to a full table or empty one and the last one is for if they decide to hit or leave.

#
#########################################################################
# Question 3
# Look at this section of code:
#
    # userDecision == input()
    #
    # if userDecision == "leave":
    #     print("You go home.")
    #
    # if userDecision = "all in":
    #     print("You go all in.")
#
# There is a problem with the code.
#
# What is wrong, and what should be changed? Explain why.
#
# Your answer: the second if statment needs to equal signs, so python knows just to check if they equal the same not set user decision to all in.

