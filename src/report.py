import csv


def generate_text_report(scheduled_tasks, missed_tasks, total_profit):
    with open("outputs/schedule_report.txt", "w") as file:

        file.write("TASK SCHEDULER OPTIMIZATION REPORT\n")
        file.write("=" * 50 + "\n\n")

        file.write("SCHEDULED TASKS\n")
        file.write("-" * 50 + "\n")

        for item in scheduled_tasks:
            task = item["task"]

            file.write(
                f"{task.name} | "
                f"Start: {item['start']} | "
                f"Finish: {item['finish']} | "
                f"Deadline: {task.deadline}\n"
            )

        file.write("\nMISSED TASKS\n")
        file.write("-" * 50 + "\n")

        if missed_tasks:
            for task in missed_tasks:
                file.write(task.name + "\n")
        else:
            file.write("No missed tasks\n")

        file.write("\n")
        file.write(f"TOTAL PROFIT: {total_profit}\n")


def generate_csv_report(scheduled_tasks):
    with open(
        "outputs/schedule_report.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Task",
                "Start Time",
                "Finish Time",
                "Deadline"
            ]
        )

        for item in scheduled_tasks:
            task = item["task"]

            writer.writerow(
                [
                    task.name,
                    item["start"],
                    item["finish"],
                    task.deadline
                ]
            )