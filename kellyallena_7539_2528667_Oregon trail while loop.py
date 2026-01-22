import random
miFromOreg=2000
food=500
health=5
month=3
day=1
DayInMonth=[0,31,28,31,30,31,30,31,31,30,31,30,31] 
daysINmonth=DayInMonth[month]
##Name: checkGameOver()
##Purpose: Check if there are any condition that will end the game
##Input: None
##Return: True
def checkGameOver():
    global day, health
    if miFromOreg>0 and month==12 and day==31:
        print("Game Over! Reason: Ran out of time")
        health=-1
    elif food==0:
        print("Game Over! Reason: Starvation")
        health=-1
    elif health==0:
        print("Game Over! Reason: Death")
        health=-1
#Name: eat_func
#Purpose: Consume five pounds of food
#Input: None
#Return: none
def eat_func():
    global food
    food=food-5
##Name: sick_func()
##Purpose: choose 2 random days of the month to be sick
##Input: None
##Return: none
def sick_func():
    global health,sick1,sick2,day,daysINmonth
    if day==1:
        sick1=random.randint(1,daysINmonth)
        sick2=random.randint(1,daysINmonth)
    if sick1==sick2:
        sick1=random.randint(1,daysINmonth)
    if sick2==day or  sick1==day:
        health-=1
        print("You got sick!")
#Name:lastDay
#Purpose:checks if is last day of month
#Input(s):none
#Return(s):none
def lastDay():
    global daysINmonth
    global day
    if day==daysINmonth:
        return True
    else:
        return False
#Name:nextDAY()
#Purpose:advance by one day
#Input(s):none
#Return(s):none
def nextDAY():
    global month
    global day
    if lastDay()==True:
        month+=1
        day=1
    else:
        day+=1
    eat_func()
    checkGameOver()
    sick_func()
#Name:advanceGameDay
#Purpose:advance 
#Input(s):numDayAd
#Return(s):none
def advanceGameDay(numDayAd):
    while numDayAd>0:
        nextDAY()
        numDayAd-=1
##Name:status_func()
##Purpose: 
##Input:None
##Return:none
def status_func():
    global miFromOreg
    global health
    global day
    global month
    global food
    global day
    print('Miles to Oregon=',miFromOreg,'Health =',health,'Food =',food,'Month =',month,'Day =',day)
#Name: quit_func
#Purpose: End game
#Input: None
#Return: none
def quit_func():
    global health
    health=-1
#Name:travel
#Purpose:Reduces distance remaining by 30-60 miles (random) and calls nextDay 3-7 times (random).
#Input(s):none
#Return(s):none
def travel():
    global miFromOreg
    reduce=random.randint(30,60)
    miFromOreg=miFromOreg-reduce
    callNum=random.randint(2,5)
    advanceGameDay(callNum)
#Name:rest
#Purpose:Increases health 1 level (up to 5 maximum) and calls nextDay between 2-5 times (random).
#Input(s):none
#Return(s):none
def rest():
    global health
    if health==5:
        print("You are already at max health")
    else:
        health+=1
    callNum=random.randint(2,5)
    advanceGameDay(callNum)  
#Name:hunt
#Purpose:Adds 100 lbs of food and calls nextDay between 2-5 times (random).
#Input(s):none
#Return(s):none
def hunt():
    global food
    food+=100
    callNum=random.randint(2,5)
    advanceGameDay(callNum)
#Name:helpFunc
#Purpose:lists all the commands
#Input(s):none
#Return(s):none
def helpFunc():
    print("The commands are: Travel, Rest, Hunt, Status, Help, or Quit.")
sick_func()
miFromOreg=2000
food=500
health=5
month=3
day=1
name=input("What is your name?")
print("Welcome to The Oregon Trail,",name,"! Your goal is to travel from St. Louis, Missouri 2000 miles to Oregon City, Oregon before December 31st.\n1.You will start with 500 pounds of food and you have 5 health.\n2.You will randomly get sick 2 times during every month.\n3.You will consume 5 pounds of food per day.\n")
print("In each turn, you can enter any of the following options: Travel, Rest, Hunt, Status, Help, or Quit.\n")
while food>0 and health>0  and month<=12 and day<=31 and miFromOreg>0:
    choice=input("What would you like to do?")
    if choice=="travel":
        travel()
    elif choice=="rest":
        rest()
    elif choice=="hunt":
        hunt()
    elif choice=="quit":
        quit_func()
    elif choice=="status":
        status_func()
    elif choice=="help":
        helpFunc()
    else:
        print("That is not a valid command please try again")
if miFromOreg<=0:
    monthTime=month-3
    dayTime=day
    print(f"Congratulations! You made it to Oregon City in {monthTime} months and {dayTime} days!")
