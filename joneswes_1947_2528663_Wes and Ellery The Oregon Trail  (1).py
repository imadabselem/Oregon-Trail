#Wes Jones and Ellery Kloc

print("Welcome to Oregon Trail! The worlds best text-based video game! \n Read the rules and enjoy the game!")
print("The goal is to travel from St. Louis, Missouri to Oregon City Oregon (2000 miles) by Dec 31st.\n However, the trail is arduous. Each day costs you food and health. You can hunt and rest, \n but you have to get there before winter!")

############Imports############################

import random

#########  Define Variables #######################

month = 3
day = 1
DAYS_IN_MONTH = [0,31,29,31,30,31,30,31,31,30,31,30,31]
MONTHS = ["None", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
name = "none"
lbs_food = 500
miles_to_go = 2000
health = 5
playing = True
player_position = 0
player_choice = "choice"

sick_day_1_31 = 0
sick_day_2_31 = 0

sick_day_1_30 = 0
sick_day_2_30 = 0

sick_day_1_29 = 0
sick_day_2_29 = 0

attacked_day_1_31 = 0
attacked_day_1_30 = 0
attacked_day_1_29 = 0

#########  Define Functions #######################

#Name: make_attacked_days
#Purpose: creates random day for animal attack days for each month
#Inputs: none
#Returns: none
def make_attacked_days():
    global attacked_day_1_31
    global attacked_day_1_30
    global attacked_day_1_29

    attacked_day_1_31 = random.randint(1, 31)

    attacked_day_1_30 = random.randint(1, 30)

    attacked_day_1_29 = random.randint(1, 29)

#Name: attacked
#Purpose: causes wild animals to attack the player and reduces health by 1
#Inputs: none
#Returns: none
def attacked():
    global health
    health -= 1
    if health < 0:
        health = 0
    print("You got attacked by wild animals today! Your health has decreased!")

#Name: check_if_attacked
#Purpose: Checks if the player has been attacked
#Inputs: none
#Returns: none
def check_if_attacked():
    if DAYS_IN_MONTH[month] == 31:
        chance_of_attack = random.randint(1, 2)
        if day == attacked_day_1_31:
            if chance_of_attack == 2:
                attacked()

    elif DAYS_IN_MONTH[month] == 30:
        chance_of_attack = random.randint(1, 2)
        if day == attacked_day_1_30:
            if chance_of_attack == 2:
                attacked()
                
    elif DAYS_IN_MONTH[month] == 29:
        chance_of_attack = random.randint(1, 2)
        if day == attacked_day_1_29:
            if chance_of_attack == 2:
                attacked()

#Name: make_sick_days
#Purpose: creates random days for each month when they player is sick
#Inputs: none
#Returns: none
def make_sick_days():
    global sick_day_1_31, sick_day_2_31
    global sick_day_1_30, sick_day_2_30
    global sick_day_1_29, sick_day_2_29

    sick_day_1_31 = random.randint(1, 31)
    sick_day_2_31 = random.randint(1, 31)

    sick_day_1_30 = random.randint(1, 30)
    sick_day_2_30 = random.randint(1, 30)

    sick_day_1_29 = random.randint(1, 29)
    sick_day_2_29 = random.randint(1, 29)

#Name: sick
#Purpose: makes the player sick and reduces health by 1
#Inputs: none
#Returns: none
def sick():
    global health
    health -= 1
    if health < 0:
        health = 0
   
    print("You got sick today. Your health has decreased!")

#Name: check_sick
#Purpose: Checks if the player is sick
#Inputs: none
#Returns: none
def check_sickness():
    if DAYS_IN_MONTH[month] == 31:
        if day == sick_day_1_31:
            sick()
        if day == sick_day_2_31:
            sick()

    elif DAYS_IN_MONTH[month] == 30:
        if day == sick_day_1_30:
            sick()
        if day == sick_day_2_30:
            sick()

    elif DAYS_IN_MONTH[month] == 29:
        if day == sick_day_1_29:
            sick()
        if day == sick_day_2_29:
            sick()

#Name: checkGameOver
#Purpose: checks if any condition for the game to end has been met.
#Inputs: none
#Returns: if playing = False
def checkGameOver():
    global playing
    last_month = "December"
    if miles_to_go <= 0:
        print("You have survived the Oregon trail & reached Oregon City!!!")
        playing = False
    
    elif lbs_food <=0:
        print("You ran out of food and starved to death, GAME OVER!")
        playing = False

    elif health <= 0:
        print("You died!!! GAME OVER!")
        playing = False

#Name: travel
#Purpose: moves you randomly between 30-60 miles and takes 3-7 days (random)
#Inputs: none
#Returns: none
def travel():
    global miles_to_go, player_position, day, random_days

    random_miles = random.randint(30, 60)
    random_days = random.randint(3, 7)

    miles_to_go -= random_miles
    player_position += random_miles
    advance_game_clock(random_days)
    
#Name: rest
#Purpose: increases health 1 level (up to 5 maximum) and takes 2-5 days (random)
#Inputs: none
#Returns: none
def rest():
    global health, random_rest_days

    if health == 5:
        print("You cant rest, you have the maximum health.")
        random_rest_days = 0
    else:
        health += 1
        random_rest_days = random.randint(2, 5)
        advance_game_clock(random_rest_days)

#Name: hunt
#Purpose: adds 100 lbs of food and takes 2-5 days (random)
#Inputs: none
#Returns: none
def hunt():
    global lbs_food, random_hunt_days

    lbs_food += 100
    random_hunt_days = random.randint(2, 5)
    advance_game_clock(random_hunt_days)

#Name: status
#Purpose: lists food, health, distance traveled, and day.
#Inputs: none
#Returns: none
def status():
    print("Players stats:")
    print("Food:",lbs_food)
    print("Date:", MONTHS[month], day)
    print("Miles left:",miles_to_go)
    print("Health:",health)

#Name: help
#Purpose: lists all the commands
#Inputs: none
#Returns: none
def help():
    print("You can choose one of these commands:")
    print("travel: move forward along the trail")
    print("rest: can recover 1 health")
    print("hunt: can get more food")
    print("status: see your current stats")
    print("help: shows player options")
    print("quit: ends the game")

#Name: quit
#Purpose: will end the game.
#Inputs: none
#Returns: if playing = false
def quit():
    global playing
    playing = False
    print("Your journey has ended.")

#Name: is_last_day
#Purpose: determines if the day is the last day of the current month
#Inputs: none
#Returns: True if day is the last day of the month or False
def is_last_day():
    global day
    global month
    global DAYS_IN_MONTH
    if day == DAYS_IN_MONTH[month]:
        return True
    else:
        return False

#Name: next_day
#Purpose: advances the game clock only one day
#Inputs: None
#Returns: if playing = False
def next_day():
    global day, month, playing
    if not is_last_day():
        day+=1
    else:
        day=1
        month+=1
        make_sick_days()
        make_attacked_days()

    if month == 12 and day == 31 and miles_to_go > 0:
        print("Winter came for house ",name," GAME OVER!")
        playing = False
        return
    
    consume_food()
    if lbs_food <= 0:
        print("You ran out of food and starved to death, GAME OVER!")
        playing = False
        return
    check_sickness()
    check_if_attacked()

#Name: advance_game_clock
#Purpose: advances the game clock by a specified number of days
#Inputs: num_days_to_advance
#Returns: none
def advance_game_clock(num_days_to_advance):
    global day
    global month
    global DAYS_IN_MONTH
    global playing
    while num_days_to_advance > 0 and playing:
        next_day()
        num_days_to_advance -= 1
    
#Name: consume_food
#Purpose: takes away the 5 lbs of food a player eats a day
#Inputs: none
#Returns: none
def consume_food():
    global lbs_food
    lbs_food -= 5
    if lbs_food < 0:
        lbs_food = 0


##########MAIN PROGRAM ######################

make_sick_days()
make_attacked_days()

while playing == True:
    while name == "none":
        name = input("What is your name: ")

    player_choice = input("What would you like to do?: ")

    if player_choice == "travel":
        travel()
    elif player_choice == "rest":
        rest()
    elif player_choice == "hunt":
        hunt()
    elif player_choice == "status":
        status()
    elif player_choice == "help":
        help()
    elif player_choice == "quit":
        quit()
    else:
        print("That is not and available option you can type 'help' if you need to understand the choices.")

    checkGameOver()