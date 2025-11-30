expensesList=[]
print("WELCOME TO EXPENSE TRACKER")
while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expense")
    print("3. View Total Expense")
    print("4. Exit")
    choice=int(input("Please enter your choice:"))
    if(choice==1):
        date=input("Enter date of expense:")
        category=input("Type of expense(food,travel,shopping,education)")
        description=input("Any other detail")
        amount=float(input("Enter the amount"))

        expense={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }
        expensesList.append(expense)
        print("Expense Added Successfully!")
    elif(choice==2):
        if(len(expensesList)==0):
            print("No Expense Added")
        else:
            print("====ALL EXPENSES====")
            count=1
            for i in expensesList:
                print(f"{count}->{i['date']},{i['category']},{i['description']},{i['amount']}")
                count+=1
    elif(choice==3):
        total=0
        for i in expensesList:
            total=total+i["amount"]
        print("TOTAL EXPENSE =",total)
    elif(choice==4):
        print("THANKS FOR USING OUR SYSTEM!")
        break
    else:
        print("INVALID CHOICE")
        