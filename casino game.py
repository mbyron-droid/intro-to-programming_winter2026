print("You're at the casino, the only available table is blackjack. Would you like to [play], or [go home]?")
userAnswer = input()

if userAnswer == "go home":
  print("Good choice! Gambling is risky and can lose you lots of money.")
if userAnswer == "play":
    print("You see two tables, one has one open spot while the other has many. Do you go to the [empty] or [full table]?(")
    userTable = input()
    if userTable == "empty":
        print("As you walk to the table, you realize that it is empty for a reason. The dealer gives you an intimidating look and you get scared and go home.")
    if userTable == "full":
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
#The program will say You see two tables, one has one open spot while the other has many. Do you go to the [empty] or [full table]? then say
#As you join the table, everyone starts chanting 'All or nothing,' and go all in. Do you follow them and [go all in] or do you get up and [leave]?
#then it will say You turn around and go home. As you're walking down the street, you get a feeling of regret and wish you went all in.
#
#
#
#
####################################################################
# Question 2:
# Look at these three variables:
#
    # userAnswer = input()
    # userTable = input()
    # userDecision = input()
#
# Explain what information each variable stores and why the program needs three different variables instead of using userAnswer for everything.
#
# Your answer: the variable answer saves whether or not you go home or play, the table variable saves the answers empty or full, and the decision variable saves the answers leave or go all in
#by using three different variable we can save the different values easier.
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
# Your answer:
#userDecision== input() should be userDecision = input()
#userDecision = "all in": should be user Decision == "all in":
# one equal sign saves the value and two equal signs compare the value if it is the same or not