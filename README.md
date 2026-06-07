# Task Scheduler Optimization System

## Overview

The Task Scheduler Optimization System is a Data Structures and Algorithms (DSA) project that optimizes task execution using Greedy Algorithms and Priority Queues (Heap). The system schedules tasks based on priority and deadlines, minimizes missed deadlines, and maximizes total profit.

This project demonstrates scheduling concepts used in operating systems, project management tools, cloud computing environments, and enterprise resource planning systems.

---

## Features

- Task Management using CSV files
- Object-Oriented Programming (OOP)
- Task Sorting by Deadline
- Priority Queue (Heap) Implementation
- Greedy Scheduling Algorithm
- Missed Deadline Detection
- Profit Calculation
- Performance Dashboard
- CSV Report Generation
- Text Report Generation

---

## DSA Concepts Used

### Data Structures

- Array/List
- Priority Queue (Heap)
- Dictionary

### Algorithms

- Sorting Algorithm
- Greedy Scheduling Algorithm
- Priority-Based Scheduling

### Time Complexity

| Operation | Complexity |
|------------|------------|
| Sorting | O(n log n) |
| Heap Insert | O(log n) |
| Heap Remove | O(log n) |
| Scheduling | O(n log n) |

---

## Project Structure

```text
Task-Scheduler-Optimization-System/
│
├── data/
│   └── tasks.csv
│
├── outputs/
│   ├── schedule_report.txt
│   └── schedule_report.csv
│
├── src/
│   ├── task.py
│   ├── scheduler.py
│   └── report.py
│
├── images/
│   ├── image1.png
│   ├── image2.png
│   ├── image3.png
│   └── image4.png
│
├── docs/
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Input Dataset

```csv
Task,Priority,Deadline,ExecutionTime,Profit
Backend API,5,10,3,100
Frontend UI,4,8,2,80
Database Setup,3,6,2,70
Testing,2,12,3,60
Deployment,1,15,2,50
```

---

## Workflow

```text
Task Input
     │
     ▼
Validation
     │
     ▼
Sort By Deadline
     │
     ▼
Priority Queue
     │
     ▼
Greedy Scheduling
     │
     ▼
Timeline Generation
     │
     ▼
Performance Analysis
     │
     ▼
Report Generation
```

---

## How to Run

### Clone Repository

```bash
git clone <repository-url>
cd Task-Scheduler-Optimization-System
```

### Run Project

```bash
python main.py
```

---

## Sample Output

```text
OPTIMIZED TASK SCHEDULE

Backend API | Start: 0 | Finish: 3 | Deadline: 10
Frontend UI | Start: 3 | Finish: 5 | Deadline: 8
Database Setup | Start: 5 | Finish: 7 | Deadline: 6
Testing | Start: 7 | Finish: 10 | Deadline: 12
Deployment | Start: 10 | Finish: 12 | Deadline: 15

MISSED TASKS

Database Setup

TOTAL PROFIT

290
```

---

## Performance Dashboard

The system provides:

- Total Tasks
- Completed Tasks
- Missed Tasks
- Success Rate
- Total Profit Earned
- Average Execution Time

---

## Generated Reports

### Text Report

```text
outputs/schedule_report.txt
```

### CSV Report

```text
outputs/schedule_report.csv
```

---

## Screenshots

### Project Structure
![Project Structure](images/image1.png)

### Sorted Tasks Output
![Sorted Tasks Output](images/image2.png)

### Optimized Schedule
![Optimized Schedule](images/image3.png)

### Performance Dashboard
![Performance Dashboard](images/image4.png)

---

## Real-World Applications

- Operating System Task Scheduling
- Cloud Resource Scheduling
- Project Management Systems
- Workforce Scheduling
- Manufacturing Planning
- Sprint Planning
- Production Scheduling
- Resource Optimization

---

## Learning Outcomes

Through this project, I learned:

- Heap Data Structure
- Priority Queue Operations
- Greedy Algorithms
- Scheduling Optimization Techniques
- CSV Data Processing
- Python OOP Concepts
- Report Generation
- Algorithm Analysis
- GitHub Project Documentation

---

## Future Improvements

- Flask-Based Web Dashboard
- Interactive Gantt Charts
- Database Integration
- Multi-User Scheduling
- Machine Learning-Based Predictions
- Task Dependency Management
- Advanced Optimization Algorithms

---

## Interview Explanation

### Explain Your Project

The Task Scheduler Optimization System is a DSA-based application that optimizes task execution order using Greedy Algorithms and Priority Queues. The system accepts tasks with priorities, deadlines, execution times, and profit values. It schedules tasks efficiently to reduce missed deadlines and maximize total profit. The project demonstrates practical use of sorting algorithms, heaps, scheduling logic, and performance analysis commonly used in operating systems, cloud computing, and project management software.

---

## Author
S. Hemalatha
Developed as part of a Data Structures and Algorithms (DSA) learning project to demonstrate scheduling optimization using Greedy Algorithms and Priority Queues.