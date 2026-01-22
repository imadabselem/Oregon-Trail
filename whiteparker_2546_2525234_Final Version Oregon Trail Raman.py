# --- Imports --- #

import random

# --- Functions --- #

#Name: calender
#Purpose: converts number of days into a month and day
#Inputs: days left
#Ouputs: list [month name, day of week, month number, day number]

def calender(days_left):
    if days_left > 305:
        print("Invalid days_left input.")
    elif days_left <= 306 and days_left > 275:
        month = "March"
        monthnum = 3
        inmonth = days_left - 275
        day = abs(inmonth - 31)
    elif days_left <= 275 and days_left > 245:
        month = "April"
        monthnum = 4
        inmonth = days_left - 245
        day = abs(inmonth - 30)
    elif days_left <= 245 and days_left > 214:
        month = "May"
        monthnum = 5
        inmonth = days_left - 214
        day = abs(inmonth - 31)
    elif days_left <= 214 and days_left > 184:
        month = "June"
        monthnum = 6
        inmonth = days_left - 184
        day = abs(inmonth - 30)
    elif days_left <= 184 and days_left > 153:
        month = "July"
        monthnum = 7
        inmonth = days_left - 153
        day = abs(inmonth - 31)
    elif days_left <= 153 and days_left > 122:
        month = "August"
        monthnum = 8
        inmonth = days_left - 122
        day = abs(inmonth - 31)
    elif days_left <= 122 and days_left > 92:
        month = "September"
        monthnum = 9
        inmonth = days_left - 92
        day = abs(inmonth - 30)
    elif days_left <= 92 and days_left > 61:
        month = "October"
        monthnum = 10
        inmonth = days_left - 61
        day = abs(inmonth - 31)
    elif days_left <= 61 and days_left > 31:
        month = "November"
        monthnum = 11
        inmonth = days_left - 31
        day = abs(inmonth - 30)
    elif days_left <= 31 and days_left > 0:
        month = "December"
        monthnum = 12
        inmonth = days_left
        day = abs(inmonth - 31)
    partweek = days_left % 7
    if partweek == 1:
        week = "Monday"
    elif partweek == 2:
        week = "Tuesday"
    elif partweek == 3:
        week = "Wednesday"
    elif partweek == 4:
        week = "Thursday"
    elif partweek == 5:
        week = "Friday"
    elif partweek == 6:
        week = "Saturday"
    elif partweek == 0:
        week = "Sunday"
    return [month, week, monthnum, day]

#Name: sick
#Purpose: Handles the choosing of sick days and the reduction of health on those sick days
#Input(s): None
#Output(s): None

def sick():
    global health
    global days_left
    global sickday1
    global sickday2
    date = calender(days_left)
    month = date[2]
    day = date[3]
    if day == 1 or days_left == 305:
        sickday1 = 0
        sickday2 = 0
        if month == 4 or month == 6 or month == 9 or month == 11:
            sickday1 = random.randint(1,30)
            sickday2 = random.randint(1,30)
        elif month == 3 or month == 5 or month == 7 or month == 8 or month == 10 or month == 12:
            sickday1 = random.randint(1,31)
            sickday2 = random.randint(1,31)
    if day == sickday1 and day == sickday2:
        health -= 2
        print("You got very sick")
    elif day == sickday1:
        health -= 1
        print("you got sick")
    elif day == sickday2:
        health -= 1
        print("you got sick")

#Name: eat
#Purpose: Reduces food by 5 pounds
#Input(s): None
#Output(s): None

def eat():
    global food
    food -= 5

#Name: nextDay
#Purpose: advances the day by 1
#Input(s): number of times run
#Output(s): None

def nextDay(times):
    global days_left
    if times > days_left:
        times = days_left
    while times > 0:
        eat()
        sick()
        days_left -= 1
        Check_Game_End()
        times -= 1

#Name: hunt
#Purpose: Adds 100 lbs of food and calls nextDay between 2-5 times
#Input(s): None
#Output(s): None

def hunt():
    global food
    numberdays = 0
    numberdays = random.randint(2,5)
    nextDay(numberdays)
    food += 100
    print("The hunting was good, youve gained some food.")

#Name: travel
#Purpose: Reduces distance remaining by 30-60 miles (random) and calls nextDay 3-7 times
#Input(s): None
#Output(s):None

def travel():
    global distance
    numberdays = 0
    numberdays = random.randint(3,7)
    numberdistance = 0
    numberdistance = random.randint(30,60)
    nextDay(numberdays)
    distance -= numberdistance

#Name: rest
#Purpose: takes time to increase health to max 
#Input(s): None
#Output(s): None

def rest():
    global health
    if health < 5:
        health += 1
        nextDay(random.randint(2,5))
        print("You rest and feel rejuvinated upon waking up.")
    else:
        print("You`re far too awake to take a nap right now.")


#Name: Check_Game_End
#Purpose: Checks if the game should be over
#Input(s): none
#Output(s): win lose neither
    
def Check_Game_End():
    global end
    if food <= 0:
        end = [1,'a lack of ample sustenance.']
    elif health <= 0:
        end = [1,'dysentery.']
    elif days_left <= 0:
        end = [1,'the winters cold freezing their body completely.']
    elif distance <= 0:
        end = [2,'got to oregon']

#Name: Status
#Purpose: Displays your current status
#Input(s): none
#Output(s): none
def status():
    global days_left
    global food
    global distance_traveled
    global health
    rday = calender(days_left)
    print(f"{playername} has {food} LBs of food left {health} health left {distance} distance left and it is {rday[3]} of {rday[0]}.")

#Name: Help
#Purpose: Helps the player with controls
#Input(s): none
#Output(s): none
def help():
    print('''
You can:

    1. Travel
    2. Rest
    3. Hunt
    4. Status
    5. Help
    6. Quit
    ''')

#Name: quit
#Purpose: ends the game
#Inputs: none
#outputs: none

def quit():
    global end
    end = [3,'quit']

# --- Variables --- #

days_left = 305
food = 500
distance = 2000
health = 5
end = [0,'playing']
day = 0
month = 0
sickday1 = 0
sickday2 = 0
playername = input("What is your name?: ")
print('''FIN: Welcome to the OREGON TRAIL, an adventure across the UNITED STATES to find greater pastures out West!
You have until December 31st to travel 2000 MILES in search of a bright future! Good luck, and safe travels!

''')
while end[0] == 0:
    choice = input(f'''{distance} miles remaining.
What do you want to do: (type help to see possible options)\n''').lower()
    
    if choice == '1' or choice == 'travel':
        travel()
    elif choice == '2' or choice == 'rest':
        rest()
    elif choice == '3' or choice == 'hunt':
        hunt()
    elif choice == '4' or choice == 'status':
        status()
    elif choice == '5' or choice == 'help':
        help()
    elif choice == '6' or choice == 'quit':
        quit()
    else:
        print("invalid choice")

if end[0] == 1:
    print(f"{playername} has died. {playername}'s death was due to {end[1]}")
elif end[0] == 2:
    print("Congragulations, {playername} made it to Oregon! As a bonus, you didnt die!")
elif end[0] == 3:
    print("Quitter.")
