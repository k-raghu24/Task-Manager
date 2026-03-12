import os
#Including os module for finding if the file is exist there
import csv
#Including csv module for using csv files

FILE_NAME = "Tasks.txt"
FILE_NAME2 = "Tasks1.csv"
#Loading tasks into dictionary
def load_task():
    tasks = {}
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,"r") as file:
            for line in file:
                task_id , title , status , priority , deadline = line.strip().split('|')
                tasks[int(task_id)] = {"Title":title , "Status":status , "Priority":priority , "Deadline":deadline}
    return tasks

#Saving Task into a file
def save_task(tasks):
    with open(FILE_NAME,"w") as file:
        for task_id , task in tasks.items():
            file.write(f"{task_id} | {task['Title']} | {task['Status']} | {task['Priority']} | {task['Deadline']}\n")
    print("Datas Saved in file")

#Export to CSV file
def convert_to_csv(tasks):
    with open(FILE_NAME2,"w",newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Task Id","Title","Status","Priority","Deadline"])
        for task_id , task in tasks.items():
            writer.writerow([task_id , task['Title'] , task['Status'] , task['Priority'] , task['Deadline']])
            
    print("File exported as csv format")
#Adding task
def add_task(tasks):
    title = input("Enter title:")
    priority = input("Enter priority:")
    deadline = input("Enter deadline:")
    task_id = max(tasks.keys() , default = 0)+1
    tasks[task_id] = {"Title":title , "Status":"Incomplete" , "Priority":priority , "Deadline":deadline}
    print(f"Task {title} added")

#Viewing task
def view_task(tasks):
    if not tasks:
        print("Not available")
    else:
        for task_id , task in tasks.items():
            print(f"[{task_id}] , {task['Title']} , {task['Status']} , {task['Priority']} , {task['Deadline']}")

#Mark_task as complete
def mark_complete(tasks):
    for task_id , task in tasks.items():
        print(f"[{task_id}] , {task['Title']} , {task['Status']} , {task['Priority']} , {task['Deadline']}")
    task_id = int(input("Enter task id to mark as done:"))
    if task_id in tasks:
        tasks[task_id]['Status'] = "Completed"
        print(f"{tasks[task_id]['Title']} is marked as completed.")
    else:
        print("Task not found.")

#Delete task
def delete_task(tasks):
    task_id = int(input("Enter task id to delete:"))
    if task_id in tasks:
        deleted = tasks.pop(task_id)
        print(f"'{deleted['Title']}' is deleted.")
    else:
        print("Task not found.")

def main():
    tasks = load_task()
    while True:
        print("1.Add Task\n")
        print("2.View Task\n")
        print("3.Task to mark as done\n")
        print("4.Delete task\n")
        print("5.Save task\n")
        print("6.Exit\n")
        choice = int(input("Enter your choice:"))
        if choice == 1:
            add_task(tasks)
        elif choice == 2:
            view_task(tasks)
        elif choice == 3:
            mark_complete(tasks)
        elif choice == 4:
            delete_task(tasks)
        elif choice == 5:
            save_task(tasks)
            convert_to_csv(tasks)
        elif choice == 6:
            print("Exiting...")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()