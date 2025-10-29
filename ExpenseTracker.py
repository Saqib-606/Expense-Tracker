# Expense Tracker (Budget Manager)
import json  # For File Handling Operations

def loadData () :
    try :
        with open ("Tracker.json", "r") as f :
            return json.load (f)
    except FileNotFoundError :
        return {} # Empty dic

def saveData () :
    with open ("Tracker.json", "w") as f :
        json.dump (allExpenses, f, indent=4)

allExpenses = []  # Empty list to Store All The Expenses

def addExpense () :
    newExpenses = []  # Only For Current Expenses or Categories

    while True :
        expense = {}  # Empty dic

        expense ["Category"] = input ("\nEnter Category:")
        expense ["Amount"] = int (input ("Enter Amount:"))
        expense ["Note"] = input ("Enter Note:")

        allExpenses.append (expense)
        newExpenses.append (expense)  # Track Only New Ones
        
        moreExpense = input ("Do You Want to Add Another Expense (y/n):")
        if moreExpense.lower () != "y" :
            break

    # print only the new categories added in Current run, New Ones        
    print ("\nExpenses Added Successfully!")
    print ("Categories Added!")
    for exp in newExpenses :
        print (f"- {exp ['Category']}")

def removeExpense () :
    userinput = input ("Enter Category Name To Remove Expense:")
    found = False  # Flag Varialbe
    for exp in allExpenses :
        if exp ["Category"] == userinput :
            allExpenses.remove (exp)
            found = True
            print (f"{userinput} Expense Has Been Removed!")
            break
    
    if not found :
        print ("The Specified Category Does Not Exist in the Expense List!")
    
def viewExpenses () :
    if not allExpenses :
        print ("No Expenses Recorded Yet!")
        return
    
    print ("\n=== All Expenses ===")
    for exp in allExpenses :
        print (f"{exp}")

def categoryWiseSummary () :
    categorySummary = {}
    for exp in allExpenses :
        category = exp ["Category"] 
        amount = exp ["Amount"]

        if category in categorySummary :
            categorySummary [category] += amount  # if category is already Presented, Add Amount
        else :  # if not, MAke New Entry
            categorySummary [category] = amount

    print ("\n=== Category Wise Summary ===")
    for cat, total in categorySummary.items () :
        print (f"{cat} : {total}")

def calculteTotalExpense () :
    total = 0
    for exp in allExpenses :
        total = total + exp ["Amount"]
        
    print ("\n=== Total Expenses ===")    
    print (F"Your Total Expense is :{total}!")

allExpenses = loadData () # Load Data From JSON As the Program Start, Fetching Data From File To Memory

while True :
    print ("\n=== Expense Tracker ===")
    print ("1) To Add Expense!")
    print ("2) To Remove Expense!")
    print ("3) To View Expenses!")
    print ("4) Category Wise Summary!")
    print ("5) Total Expense!")
    print ("6) Save & Exit!")

    userchoice = int (input ("Enter Your Choice:"))

    if userchoice == 1 :
        addExpense ()
        saveData ()
    elif userchoice == 2 :
        removeExpense ()
        saveData ()
    elif userchoice == 3 :
        viewExpenses ()
        saveData ()
    elif userchoice == 4 :
        categoryWiseSummary ()
        saveData ()
    elif userchoice == 5 :
        calculteTotalExpense ()
        saveData ()
    elif userchoice == 6 :
        saveData ()
        break
    else :
        print ("Invalid Choice, Please Try Again!")