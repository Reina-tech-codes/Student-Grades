# This is a program that manages student grades. 

students = {"Alice", "Ben", "Chloe", "David"}
for student in students:
    grades = int(input(f"Enter the grade for {student}: "))
    print(f"{student}'s grade is {grades}.")
    