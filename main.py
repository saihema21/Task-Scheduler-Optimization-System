from src.report import generate_text_report, generate_csv_report
import csv
from src.task import Task
from src.scheduler import schedule_tasks


def load_tasks(file_path):
    tasks = []

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            task = Task(
                row["Task"],
                row["Priority"],
                row["Deadline"],
                row["ExecutionTime"],
                row["Profit"]
            )

            tasks.append(task)

    return tasks


# Load Tasks
tasks = load_tasks("data/tasks.csv")

# Original Task List
print("\n" + "=" * 70)
print("ORIGINAL TASK LIST")
print("=" * 70)

for task in tasks:
    print(task)

# Sort by Deadline
sorted_tasks = sorted(tasks, key=lambda task: task.deadline)

print("\n" + "=" * 70)
print("TASKS SORTED BY DEADLINE")
print("=" * 70)

for task in sorted_tasks:
    print(task)

# Greedy Scheduling using Priority Queue
scheduled_tasks, missed_tasks, total_profit = schedule_tasks(tasks)

print("\n" + "=" * 70)
print("OPTIMIZED TASK SCHEDULE")
print("=" * 70)

for item in scheduled_tasks:
    task = item["task"]

    print(
        f"{task.name}"
        f" | Start: {item['start']}"
        f" | Finish: {item['finish']}"
        f" | Deadline: {task.deadline}"
    )

# Missed Tasks
print("\n" + "=" * 70)
print("MISSED TASKS")
print("=" * 70)

if missed_tasks:
    for task in missed_tasks:
        print(task.name)
else:
    print("No missed tasks")

# Profit Report
print("\n" + "=" * 70)
print("TOTAL PROFIT")
print("=" * 70)

print(f"Profit Earned: {total_profit}")
generate_text_report(
    scheduled_tasks,
    missed_tasks,
    total_profit
)

generate_csv_report(
    scheduled_tasks
)

print("\nReports Generated Successfully!")
print("Check outputs folder.")
# Performance Statistics

total_tasks = len(tasks)
completed_tasks = total_tasks - len(missed_tasks)

success_rate = (completed_tasks / total_tasks) * 100

average_execution_time = (
    sum(task.execution_time for task in tasks)
    / total_tasks
)

print("\n" + "=" * 70)
print("PERFORMANCE DASHBOARD")
print("=" * 70)

print(f"Total Tasks          : {total_tasks}")
print(f"Completed Tasks      : {completed_tasks}")
print(f"Missed Tasks         : {len(missed_tasks)}")
print(f"Success Rate         : {success_rate:.2f}%")
print(f"Total Profit Earned  : {total_profit}")
print(f"Average Task Time    : {average_execution_time:.2f}")