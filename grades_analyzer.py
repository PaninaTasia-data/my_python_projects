"""Project: Analyzes a dictionary of student's grades and prints statistics
"""
while True:
    try:
        num_subj = int(input("How many subjects?"))
        if num_subj > 0:
            break
        else:
            print("Please, enter a positive number")
    except ValueError:
        print("Please enter a number")
grades = {}
for i in range(num_subj):
    subject = input(f"Subject #{i + 1} : ")
    while True:
        try:
            score = int(input(f"Grade for {subject} (1-5): "))
            if 1<= score <= 5 :
                grades[subject] = score
                break
            else:
                print("Grade must be between 1 and 5")

print("\n" + "*"*20)
print("Your grades:")
for subj, score in grades.items():
    print(f"{subj}: {score}")

avg = sum(grades.values()) / len(grades)
print(f"\nAverage:{avg: .2f}")

best = max(grades, key=grades.get)
worst = min(grades, key=grades.get)
print(f"Best: {best} ({grades[best]})")
print(f"Worst: {worst} ({grades[worst]})")
