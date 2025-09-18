# Add/Delete/Show Tasks:

tasks = []

while True:
    print("\n1. Add Tasks \n2. Delete Tasks\n3. Show Tasks\n4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        task = input("New tasks:")
        tasks.append(task)
    elif choice == "2":
        task = input("Tasks to remove: ")
        if task in tasks:
            tasks.remove(task)
        else:
            print("This task was not found.")
    elif choice == "3":
        print("Tasks List:", tasks)
    elif choice == "4":
        break
    else:
        print("Invalid selection")
