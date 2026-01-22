#Oregon Trail Project
import random
#-------------------------Variables--------------------#
glb_miles = 0
glb_food = 500
glb_health = 5
glb_day = 1
glb_month = 3
game_over = False
glb_wild = random.randint(1,31)
glb_sick1 = random.randint(1,31)
glb_sick2 = random.randint(1,31)
glb_pname = input("Hello, what's your name?")


#-------------------------Functions--------------------#
#Name: Hunt
#Purpose: Adds 100 Ilbs of food and calls nextDay between 2-5 times(random)
#Inputs: None
#Outputs: None
def hunt():
    global glb_food
    global glb_day
    global glb_month
    glb_food += 100
    nextDaycall = random.randint(2,5)
    while nextDaycall != 0:
        nextday(glb_day,glb_month)
        nextDaycall -= 1

#Name: rest
#Purpose: Increases health 1 level (up to 5 maximum) and calls nextDay between 2-5 times (random).
#Inputs: None
#Outputs: None
def rest():
    global glb_health
    global glb_day
    global glb_month
    if glb_health < 5:
        glb_health += 1
    else:
        print("You already have maximum health")
    nextDaycall = random.randint(2,5)
    while nextDaycall > 0:
        nextday(glb_day,glb_month)
        nextDaycall -= 1

#Name: status
#purpose: to print the current stats
#Inputs: none
#Returns: None

def status():
    print('you currently traveled:',round(glb_miles,1),'\nYou have',glb_food,'pounds of food left and ',glb_health,'health remaining.\nThe date is: '+str(glb_month)+"/"+str(glb_day))

#Name: help
#purpose: to print all commands
#Inputs: None
#Returns: None

def pHelp():
        print('''here are your commands:\nstatus\ntravel\nhunt\nrest\neat\nhelp\nquit''')

#Name: quit
#purpose: end the game completely 
#inputs: None
#Returns: None
def pQuit():
    print("Have a good day!")
    global game_over
    game_over = True

#Name:checkgameover
#Purpose: Checks whether any condition for the game to end has been met.
#Inputs: None
#Outputs: None
def checkgameover():
    global glb_miles, glb_food, glb_health, glb_day, glb_month, glb_sick1, glb_sick2, game_over, glb_pname

    if glb_month == 1 and glb_day == 1:
        game_over = True
        status()
        print("You've died, because you did not make it to Oregon in time and froze in the cold")
        print("Better luck next time, "+glb_pname+"!")
    elif glb_miles>=2000 and (glb_health<=0 or glb_food<=0):
        game_over=True
        status()
        print("You were on the brink of death but you made it to Oregon just in time to get suplies")
        print("Congratulations, "+glb_pname+"!")
    elif glb_miles>=2000:
        game_over=True
        status()
        print("You have made it to Oregon!")
        print("Congratulations, "+glb_pname+"!")
    elif glb_health <= 0:
        game_over = True
        status()
        print("You've died, you got hurt too many times and are too weak to continue")
        print("Better luck next time, "+glb_pname+"!")
    elif glb_food <=0:
        game_over = True
        status()
        print("You've died, your food supplies are empty and you starved to death")
        print("Better luck next time, "+glb_pname+"!")

#Name: resetsick
#Purpose: Is called when you reach a new month, resets the sick list so that there are now two new days that you will get sick on in the month.
#Inputs: big(int)
#Outputs: none
def resetsick(big):
    global glb_miles, glb_food, glb_health, glb_day, glb_month, glb_sick1, glb_sick2, game_over, glb_pname

    glb_sick1 = random.randint(1,big)
    glb_sick2 = random.randint(1,big)

#Name: eat
#Purpose: Reduces food by 5 pounds each time this function is called.
#Inputs: None
#Outputs: None
def eat():
    global glb_miles, glb_food, glb_health, glb_day, glb_month, glb_sick1, glb_sick2, game_over, glb_pname
    
    glb_food=glb_food-5

#Name: nextday
#Purpose: Each time it’s called, this function advances the day by 1, calls the eat function and calls checkGameOver function. Also checks for sickness
#Inputs: the day and month
#Outputs: None
def nextday(day,month):
    global glb_miles, glb_food, glb_health, glb_day, glb_month, glb_sick1, glb_sick2, game_over, glb_pname, glb_wild
    
    day = day+1
    if month==3 and day==32:
        glb_month=month+1
        glb_day=1
        resetsick(31)
        reset_wild_animal(31)
    elif month==4 and day==31:
        glb_month=month+1
        glb_day=1
        resetsick(30)
    elif month==5 and day==32:
        glb_month=month+1
        glb_day=1
        resetsick(31)
        reset_wild_animal(31)
    elif month==6 and day==31:
        glb_month=month+1
        glb_day=1
        resetsick(30)
    elif month==7 and day==32:
        glb_month=month+1
        glb_day=1
        resetsick(31)
        reset_wild_animal(31)
    elif month==8 and day==32:
        glb_month=month+1
        glb_day=1
        resetsick(31)
    elif month==9 and day==31:
        glb_month=month+1
        glb_day=1
        resetsick(30)
        reset_wild_animal(30)
    elif month==10 and day==32:
        glb_month=month+1
        glb_day=1
        resetsick(31)
    elif month==11 and day==31:
        glb_month=month+1
        glb_day=1
        resetsick(30)
        reset_wild_animal(30)
    elif month==12 and day==32:
        glb_month=1
        glb_day=1
        resetsick(31)
    else:
        glb_day=day
    if glb_day == glb_sick1:
        damage=random.randint(1,2)
        glb_health=glb_health-damage
    if glb_day == glb_sick2:
        damage=random.randint(1,2)
        glb_health=glb_health-damage
    if glb_wild == glb_day:
        glb_health -= 1
        print("You were attacked by a wild animal!")
    eat()
    checkgameover()

#Name: wild_animal
#Purpose: Randomly picks a day for a wild animal to attack the player
#Inputs: The last day of the month
#Outputs: None
def reset_wild_animal(big):
    global glb_wild

    glb_wild = random.randint(1,big)
    
#Name: travel
#Purpose: Reduces distance remaining by 30-60 miles (random) and calls nextDay 3-7 times (random).
#Inputs: None
#Outputs: None
def travel():
    global glb_miles, glb_food, glb_health, glb_day, glb_month, glb_sick1, glb_sick2, game_over, glb_pname
    
    totalmile = random.randint(30,60)
    totalday = random.randint(3,7)
    mileperday = totalmile/totalday
    while totalday > 0 and game_over==False:
        glb_miles=glb_miles+mileperday
        nextday(glb_day,glb_month)
        totalday=totalday-1
    glb_miles = round(glb_miles,1)

#-------------------------Main game--------------------#

print(f"Welcome to Oregon Trail, {glb_pname}. The goal of Oregon Trail is to travel 2000 miles to reach Oregon City from St. Louis before 12/31. You have the options to travel, rest, hunt, check your status, ask for help, or quit. Good luck, traveler!")

while game_over == False:
    pChoice = input("What do you want to do?")
    if pChoice == "travel":
        travel()
    elif pChoice == "rest":
        rest()
    elif pChoice == "hunt":
        hunt()
    elif pChoice == "status":
        status()
    elif pChoice == "help":
        pHelp()
    elif pChoice == "quit":
        pQuit()
    else:
        print("Invalid input. Try again.")
