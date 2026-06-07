import heapq


def schedule_tasks(tasks):
    heap = []

    for task in tasks:
        heapq.heappush(
            heap,
            (-task.priority, task.deadline, task)
        )

    scheduled_tasks = []
    current_time = 0
    total_profit = 0
    missed_tasks = []

    while heap:
        _, _, task = heapq.heappop(heap)

        start_time = current_time
        finish_time = current_time + task.execution_time

        if finish_time <= task.deadline:
            total_profit += task.profit
        else:
            missed_tasks.append(task)

        scheduled_tasks.append({
            "task": task,
            "start": start_time,
            "finish": finish_time
        })

        current_time = finish_time

    return scheduled_tasks, missed_tasks, total_profit