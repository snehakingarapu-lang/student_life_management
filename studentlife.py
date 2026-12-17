students_data = []
expenses = []
study_logs = []
moods = []

def add_expense():
    print("\n--- Add Expense ---")
    item = input("What did you spend on? (ex: Tiffin, Book): ")
    try:
        amount = float(input("Amount in Rs: "))
    except:
        print("Please enter a number!")
        return
    category = input("Category (Food/Study/Travel/Fun): ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print("Expense saved!")

def view_expenses():
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses yet!")
        return
    total = 0
    for e in expenses:
        print(f"{e['item']} | {e['category']} | Rs.{e['amount']}")
        total += e['amount']
    print(f"Total Spent: Rs.{total}")
    if total > 1000:
        print("⚠️ Alert: You crossed Rs.1000 budget!")

def add_study():
    print("\n--- Add Study Log ---")
    subject = input("Subject: ")
    try:
        hours = float(input("How many hours studied? "))
    except:
        print("Please enter a number!")
        return
    study_logs.append({"subject": subject, "hours": hours})
    print("Study log saved!")

def add_mood():
    print("\n--- Add Today's Mood ---")
    mood = input("How are you feeling today? (Happy/Tired/Stressed/Excited): ")
    note = input("One line reason: ")
    moods.append({"mood": mood, "note": note})
    print("Mood saved!")

def show_summary():
    print("\n===== MY DAILY SUMMARY =====")
    total_expense = sum(e['amount'] for e in expenses)
    total_hours = sum(s['hours'] for s in study_logs)
    print(f"Total Money Spent: Rs.{total_expense}")
    print(f"Total Study Hours: {total_hours} hrs")
    print(f"Total Days Mood Tracked: {len(moods)}")
    if study_logs:
        top = max(study_logs, key=lambda x: x['hours'])
        print(f"Most Studied Subject: {top['subject']} ({top['hours']} hrs)")
    if moods:
        print(f"Last Mood: {moods[-1]['mood']} - {moods[-1]['note']}")
    print("Keep going Sneha! You are doing great!")

def main():
    while True:
        print("\n====== STUDENT LIFE MANAGER ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Add Study Log")
        print("4. Add Mood")
        print("5. Show My Summary")
        print("6. Exit")
        choice = input("Choose (1-6): ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            add_study()
        elif choice == "4":
            add_mood()
        elif choice == "5":
            show_summary()
        elif choice == "6":
            print("Bye Sneha! See you tomorrow!")
            break
        else:
            print("Invalid choice, try 1-6")

main()
