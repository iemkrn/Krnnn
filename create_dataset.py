import csv
import random

random.seed(42)

file = open("student_data.csv", "w", newline="")

writer = csv.writer(file)

writer.writerow([
    "study_hours",
    "attendance",
    "previous_marks",
    "assignment_marks",
    "sleep_hours",
    "final_marks"
])

for i in range(300):

    study = random.uniform(1, 10)
    attendance = random.randint(40, 100)
    previous = random.randint(30, 95)
    assignment = random.randint(30, 100)
    sleep = random.uniform(4, 10)

    marks = (
        previous * 0.20
        + assignment * 0.20
        + attendance * 0.20
        + study * 3
        + sleep * 1.5
        + random.uniform(-5, 5)
    )

    marks = max(0, min(100, marks))

    writer.writerow([
        round(study, 2),
        attendance,
        previous,
        assignment,
        round(sleep, 2),
        round(marks, 2)
    ])

file.close()

print("Dataset created successfully!")
print("Total student records: 300")
