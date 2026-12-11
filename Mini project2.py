#mini project
print("====================PERSONAL EXPENSE TRACKER===========================")
name = input("Enter user name: ")
name = name.strip().upper()
print("HELLO WELCOME" , name)
expense_names = []
categories = []
amounts = []

option = "yes"
while option == "yes" :

    print("Add an expense ")
    expense_name = input("Enter expense name: ")
    expense_name = expense_name.strip().lower().title()
    expense_names.append(expense_name)

    print("Expense name: " , expense_names)

    category = input("Enter category: ")
    category = category.strip().lower().title()
    categories.append(category)
    
    print("Category: " , category)

    amount = float(input("Enter amount: "))
    amounts.append(amount)
    print("Amount: " , amount)
    option = input("Do you want to add an expense: ")
    option = option.strip().lower()
    
    

total = 0

for amount in amounts:
    total = total + amount
print("Total spending:", total)

print("==========FINAL REPORT==========")
for i in range(len(expense_names)):
    print(expense_names[i], categories[i], amounts[i])


    





