import random
#VARIABLES
GameOver=False
health=2
food=500
month=3
day=1
distance_remaining=2000
DAYS_IN_MONTH = [0,31,28,31,30,31,30,31,31,30,31,30,31]
sick_day_1 = random.randint(1,DAYS_IN_MONTH[month])
sick_day_2 = random.randint(1,DAYS_IN_MONTH[month])
#---------------------------------------------------------------------------------------------------------------------
#HELP
actions=['Travel', 'Rest', 'Hunt', 'Status', 'Help', 'Quit']
###Name: help
###Purpose: prints the actions the player can do
###Input: none
###Return: none
def help():
        print("Here are your actions you can do:", actions)
#--------------------------------------------------------------------------------------------------------------------    
#QUIT
###Name: quit
###Purpose: Ends the game 
###Input: none
###Return: none
def quit():
        global GameOver
        print("GAME OVER")
        GameOver=True
#--------------------------------------------------------------------------------------------------------------------
#CHECK GAME OVER
#Name:checkGameOver
#Purpose: Each day it will check the stats to make sure they don't mean the user has failed the game
#Inputs: none
#Returns: True or False
def checkGameOver():
    global GameOver
    if health ==0:
        GameOver=True
    elif food <=0:
        GameOver=True
    elif month ==12:
            GameOver=True
    elif distance_remaining <= 0:
        GameOver=True
#---------------------------------------------------------------------------------------------------------------------
#IS LAST DAY
#Name: is_last_day
#Purpose: checks if the value of the day is the last day of the current month and return False otherwise.
#Inputs: None
#Return: True or False (boolean)
def is_last_day():
    global month, day, DAYS_IN_MONTH
    DAYS_IN_MONTH = [0,31,28,31,30,31,30,31,31,30,31,30,31]
    if day == DAYS_IN_MONTH[month]:
        return True
    else:
        return False
#----------------------------------------------------------------------------------------------------------------------
#EAT
#Name: eat
#Purpose: Reduces the food by 5 pounds each day
#Input: none
#Return: none
def eat():
        global food
        if food>=5:
            food=food-5
        else:
            GameOver=True

#---------------------------------------------------------------------------------------------------------------------
#SICK
#Name: sick
#Purpose: Handles the choosing of sick days and the reduction of health on those sick days.
#Input: None
#Return: None
def sick():
   global health
   if sick_day_1==day:
           health=health-1
           print("You have gotten ill and lost 1 health. Your current health is", health)
           if health==0:
              GameOver=True
   if sick_day_2==day:
           health=health-1
           print("You have gotten ill and lost 1 health. Your current health is", health)
           if health==0:
              GameOver=True

#---------------------------------------------------------------------------------------------------------------------------------------
#NEXT DAY
#Name: nextDay
#Purpose: advances the day clock by 1
#Inputs: None
#Returns: None
def next_day():
    global month, day, sick_day_1, sick_day_2
    eat()
    sick()
    checkGameOver()
    if is_last_day():
        sick_day_1=random.randint(1,DAYS_IN_MONTH[month])
        sick_day_2=random.randint(1,DAYS_IN_MONTH[month])
        day = 1
        month += 1
    else:
        day += 1


#---------------------------------------------------------------------------------------------------------------------
#ADVANCE GAME CLOCK
#Name: advance_game_clock
#Purpose: advance the game clock by a specified amount of days.
#Inputs: num_days_to_advance
#Return: None
def advance_game_clock(num_days_to_advance):
    counter = 0
    while counter != num_days_to_advance:
        next_day()
        counter += 1
#---------------------------------------------------------------------------------------------------------------------
#REST
#Name: rest
#Purpose: Increases health 1 level (up to 5 maximum) and calls nextDay between 2-5 times (random).
#Inputs: None
#Return: None
def rest():
    global health
    if health < 5:
        health += 1
        rest_days=random.randint(2,5)
        advance_game_clock(rest_days)
        print("You have rested for",rest_days,"days.")
    else:
        print("You are already at maximum health and will not rest.")

#----------------------------------------------------------------------------------------------------------------------
#TRAVEL
#Name:Travel
#Purpose: Reduces Distance Remaining by 30-60 miles and calls nextDay 3-7 times
#Inputs: User will say travel
#Returns: changes the day and distance remaining

def Travel():
    global distance_remaining,advance_game_clock
    miles=random.randint(30,60)
    jump=random.randint(3,7)
    print("You have traveled ",miles,"miles over the span of ",jump," days.")
    distance_remaining=distance_remaining-miles
    advance_game_clock(jump)
#----------------------------------------------------------------------------------------------------------------------
#HANDLE STATUS
#Name: handle_status
#Purpose: Changes the formatting of the month-day from 12/1 to December 1 (example)_
#Inputs: None
#Return: date
def handle_status():
    global month, day
    months = ['null', 'January', 'Febuary', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    return ("The date is {0} {1}".format(months[month], day))

#---------------------------------------------------------------------------------------------------------------------
#STATUS
#Name: status
#Purpose: Prints relevant stats (health, food, distance travel, month and day
#Inputs: None
#Returns: None
def status():
    print("You have {0} health remaining.\nYou have {1} miles remaining.\nYou have {2} food remaining.".format(health, distance_remaining, food))
    print(handle_status())
#-----------------------------------------------------------------------------------------------------------------------
#HUNT
#Name: hunt
#Purpose: adds 100 lbs of food and takes 2-5 days (random).
#Inputs: None
#Return: None
def hunt():
    global food, month, day
    hunt_jump=(random.randint(2,5))    
    food += 100
    print("You added 100 pounds of food over the course of",hunt_jump,"days:")
    advance_game_clock(hunt_jump)
#--------------------------------------------------------------------------------------------------------------------
#WELCOME MESSAGE + Main Program
print('''Hello good traveler! Welcome to the Oregon Trail. The date is March 1st, 1848, and your goal is to travel 2000
miles, from Independence Missouri to the Willamette Valley in Oregon. You have until December 31st of the same year to
complete your journey. You have 500 pounds of food; but beware, for the trail is arduous. Each day costs you food and health.
You can hunt and rest, but you have to get there before winter! Good luck!''')
playerName = input('What is your name traveler: ')
print("Hello {0}".format(playerName))
help()
while GameOver == False:
    if sick_day_1 == sick_day_2:
            sick_day_2=random.randint(1,DAYS_IN_MONTH[month])
    handle_status()
    action = input("{0}, what would you like to do: ".format(playerName)).lower()
    
    if action == "travel":
            Travel()
    elif action == "hunt":
            hunt()
    elif action == "status":
            status()
    elif action == "rest":
            rest()
    elif action == "quit":
            quit()
    elif action == "help":
            help()
    else:
        print("That is an invalid option. Try again.")
#---------------------------------------------------------------------------------------------------------------------
if health <= 0:
    print("You died of sickness. Better luck next time.")
elif food <= 0:
    print("You died of starvation")
elif month == 13:
    print("It is January 1st, you died of the cold, harsh climate.")
elif distance_remaining <= 0:
    print("YOU WON!! You got to Oregon before January 1st!!.")
