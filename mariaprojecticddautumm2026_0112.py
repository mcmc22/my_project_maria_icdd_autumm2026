#before running: python -m pip install colorama
#libraries I use: random, json, colorama
#I want to choose a random message when the task was done on time or if it was done after its deadline
import random
#I want to save the tasks in a file
import json
#I want to show the messages in green or red
from colorama import Fore, Style, just_fix_windows_console
#this makes the colors work on Windows
just_fix_windows_console()

#VARIABLES
#the name of the file where I save my tasks. it is in capital letters because it never changes
FILENAME = "home_tasks_v1.json"

#these are the lists of messages that I want to show depending on the status of the task (the program chooses one at random)
messages_ontime = ["Very good, you did it on time!", "Excellent!", "You did it!"]
messages_late = ["You did it late, but no worries, it is finally done.", "Mmm late this time. Next time it should be better."]
#dictionary with the number of each month
month_numbers = {"january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
                 "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12}
#list with the days of each month (february has 29 days, i assume that to keep it simple)
days_in_month = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
#while it is True, the menu keeps running
doing = True

#FUNCTIONS
#I define a function that loads my tasks from the file when the program starts
#if the file does not exist yet, or it is empty or damaged, the function gives back an empty list
def load_tasks():
    #I try to open the file. if something fails, the program goes to the except instead of crashing
    try:
        #I open the file in "r" mode, which means read
        file = open(FILENAME, "r")
        #json.load reads the file and changes the text into my list of dictionaries
        saved_tasks = json.load(file)
        #I close the file
        file.close()
        #I give back the list that I loaded
        return saved_tasks
    #FileNotFoundError: the file does not exist yet. ValueError: the file is empty or damaged
    except (FileNotFoundError, ValueError):
        return []

#I define a function that saves the tasks in the file
def save_tasks():
    #I open the file in "w" mode, which means write. the old content is replaced
    file = open(FILENAME, "w")
    #json.dump writes my list of tasks in the file
    json.dump(tasks, file)
    #I close the file so the data is saved
    file.close()

#I define a function that shows all the tasks
def show_tasks():
    #if the list is empty, there is nothing to show
    if len(tasks) == 0:
        print("you do not have tasks yet")
        return
    # I set the task number to 1
    task_number = 1
    #the program goes through the list, one task at a time
    for task in tasks:
        #the program checks if the task is done or not
        if task["Completed"] == True:
            status = "done"
        else:
            status = "pending"
        #the program prints the number, name, deadline and status
        print(task_number, task["Name"], "- deadline:", task["Day"], task["Month"], task["Year"], "-", status)
        task_number = task_number + 1

#I define a function that asks for a date and gives back the day, the month and the year
#"question" is the text that the program shows, so I can use the same function for two different questions
def ask_date(question):
    #I show the question
    print(question)
    #answer is False until the day and the month are correct. while it is False, the program asks again
    answer = False
    #I try to change the day into a number. if the user types letters, the program goes to the except
    while answer == False:
        try:
            day = int(input("Day (a number from 1 to 31): "))
            month = input("Month (for example december): ").lower()
            #first check: the day has to be between 1 and 31
            if day < 1 or day > 31:
                print("Please enter a day between 1 and 31!")
            #second check: the month has to be in my dictionary
            elif month not in month_numbers:
                print("Please write the name of the month correctly!")
            #third check: the day cannot be bigger than the days of that month
            #month_numbers[month] gives the number of the month. I subtract 1 because the list starts at 0
            elif day > days_in_month[month_numbers[month] - 1]:
                print("That month does not have that many days!")
            #if the three checks are ok, the answer is correct and the loop stops
            else:
                answer = True
        #if the user types letters in the day, the program shows a message instead of crashing
        except ValueError:
            print("Please enter a number for the day!")
    #the program asks again until the year is correct
    answer = False
    while answer == False:
        try:
            year = int(input("Year: "))
            if year < 2000 or year > 2100:
                print("Please enter a year between 2000 and 2100!")
            else:
                answer = True
        except ValueError:
            print("Please enter a number!")
    #I give back the three values together
    return day, month, year

#I define a function that changes a date into one number, so I can compare two dates
#for example 15 december 2026 becomes 20261215. the bigger number is the later date https://www.iso.org/iso-8601-date-and-time-format.html
def date_value(day, month, year):
    #https://stackoverflow.com/questions/28154066/how-to-convert-datetime-to-integer-in-python
    return year * 10000 + month_numbers[month] * 100 + day

#PROGRAM
#I load the saved tasks when the program starts
#this is where the list tasks is created: with the saved tasks, or empty if there is no file
tasks = load_tasks()

#program main menu. it repeats until the user chooses exit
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
        #I ask for the name of the task
        task_name = input("Which task do you want to add? ")
        #I ask for the deadline with the function ask_date. it gives back the day, the month and the year
        day, month, year = ask_date("Until which date do you have time to do it?")
        #I create a dictionary with the name, the deadline and the status (False means not done yet). then I add it to the list
        tasks.append({"Name": task_name, "Day": day, "Month": month, "Year": year, "Completed": False})
        #I save the list in the file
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
                    #I ask for the date when the task was done
                    done_day, done_month, done_year = ask_date("On which date did you complete the task?")
                    #I change the status to done (True) and I save it in the file
                    task["Completed"] = True
                    save_tasks()

                    #I change both dates into numbers to compare them
                    done_value = date_value(done_day, done_month, done_year)
                    limit_value = date_value(task["Day"], task["Month"], task["Year"])
                    #if the date when I did it is bigger than the deadline, I was late
                    if done_value > limit_value:
                        #late message in red. Style.RESET_ALL turns off the color after the message
                        print(Fore.RED + random.choice(messages_late) + Style.RESET_ALL)
                    else:
                        #on time message in green
                        print(Fore.GREEN + random.choice(messages_ontime) + Style.RESET_ALL)
                    #I show the list again, now with the task done
                    show_tasks()

    #option 4: exit
    elif option == "4":
        print("Good bye!")
        #this stops the while loop
        doing = False

    #any other option
    else:
        print("the option is not valid!")