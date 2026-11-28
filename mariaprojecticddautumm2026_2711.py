#before running: python -m pip install colorama
#libraries I use: random, json, colorama, datetime
#I want to choose a random message when the task was done on time or if it was done after its deadline
import random
#I want to save the tasks in a file
import json
#I want to show the messages in green or red
from colorama import Fore, Style, just_fix_windows_console 
#this makes the colors work on Windows
just_fix_windows_console()
#i want to show the real date
from datetime import date
#I try to load the tasks that I saved before. if the file does not exist yet, or it is empty or damaged, I start with an empty list
try:
    file = open("home_tasks.json", "r")
    tasks = json.load(file)
    file.close()
except (FileNotFoundError, ValueError):
    tasks = []
#these are the lists of messages that I want to show depending on the status of the task (the program chooses one at random)
messages_ontime = ["Very good, you did it on time!", "Excellent!", "You did it!"]
messages_late = ["You did it late, but no worries, it is finally done.", "Mmm late this time. Next time it should be better."]

#I define a function that shows all the tasks
def show_tasks():
    #if the list is empty, there is nothing to show
    if len(tasks) == 0:
        print("you do not have tasks yet")
    #I define a counter, that way the tasks show as 1, 2, 3 etc.
    task_number = 1
    #the program goes through the list, one task at a time
    for task in tasks:
        #the program checks if the task is done or not
        if task["Completed"] == True:
            status = "done"
        else:
            status = "pending"
        #the program prints the number, name, deadline and status
        print(task_number, task["Name"], "- limit: day", task["Limit"], "-", status)
        task_number = task_number + 1

#I define a function that saves the tasks in the file
def save_tasks():
    file = open("home_tasks.json", "w")
    json.dump(tasks, file)
    file.close()

#I define a function that asks for a date and gives it back
#def ask_date():
    #answer = False
    #while answer == False:
        #try:
           # day = int(input("Day (number): "))
           # month = int(input("Month (number from 1 to 12): "))
            #year = int(input("Year: "))
            #result = date(year, month, day)
            #answer = True
        #xcept ValueError:
            #print("That date does not exist. Please try again!")

doing = True

#program main menu
while doing:
    print("\n--- Home tasks ---")
    print("1. Add a task")
    print("2. See tasks list")
    print("3. Complete a task")
    print("4. Exit")
    #the user types the option
    option = input("Choose an option: ")

    #option 1: add a task
    if option == "1":
        task_name = input("Which task do you want to add? ")
        #the program asks again until the user types a number between 1 and 31. if the user types letters or nothing, the except shows a message instead of crashing.
        answer = False
        while answer == False:
            try:
                limit = int(input("Until which day of the month do you have time to do it? "))
                if limit < 1 or limit > 31:
                    print("Please enter a day between 1 and 31!")
                else:
                    answer = True
            except ValueError:
                print("Please enter a number!")
        #the program creates a dictionary with the name, the deadline day and the status, pending or done. all this information is added to the list.
        tasks.append({"Name": task_name, "Limit": limit, "Completed": False})
        save_tasks()
        print("Task was added")

    #option 2: show the tasks
    elif option == "2":
        show_tasks()

    #option 3: complete a task
    elif option == "3":
        #if the list is empty, there is nothing to complete
        if len(tasks) == 0:
            print("you do not have tasks yet")
        else:
            #show the list in a way that the user can choose
            show_tasks()
            #the program asks again until the user types a number
            answer = False
            while answer == False:
                #the program tries to convert the answer into a number
                try:
                    choice = int(input("which task number did you complete? "))
                    answer = True
                #if the user types letters or nothing, it shows a message instead of crashing
                except ValueError:
                    print("Please enter a number!")
            #check that the number exists (between 1 and the number of tasks)
            if choice < 1 or choice > len(tasks):
                print("this number does not exist")
            else:
                #the list starts at 0, so I subtract 1 to get the right task
                task = tasks[choice - 1]

                #the program checks that the task is not already done
                if task["Completed"] == True:
                    print("this task was already done")
                else:
                    #the program asks again until the user types a day between 1 and 31
                    answer = False
                    while answer == False:
                        #the program tries to convert the answer into a number
                        try:
                            day_done = int(input("Which day of the month did you complete the task? "))
                            if day_done < 1 or day_done > 31:
                                print("Please enter a day between 1 and 31!")
                            else:
                                answer = True
                        #if the user types letters or nothing, it shows a message instead of crashing
                        except ValueError:
                            print("Please enter a number!")
                    #the program changes the status to done
                    task["Completed"] = True
                    save_tasks()

                    #if the day I did it is after the deadline, I was late!
                    if day_done > task["Limit"]:
                        #late message
                        print(Fore.RED + random.choice(messages_late) + Style.RESET_ALL)
                    else:
                        #ontime message
                        print(Fore.GREEN + random.choice(messages_ontime) + Style.RESET_ALL)
                    show_tasks()

    #option 4: exit
    elif option == "4":
        print("Good bye!")
        #this stops the while loop
        doing = False

    #any other option
    else:
        print("the option is not valid!")