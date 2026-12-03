from Student.result import total
from Student.result import percentage
from Student.result import grade

n=int(input("Enter the no of subjects: "))

marks=[]

for i in range(n):
    mark=float(input(f"Enter marks for Sub {i+1}: "))
    marks.append(mark)

total_mark=total(marks)
total_percentage=percentage(marks)
total_grade=grade(total_percentage)

print("-----------marks------------")
print("Marks: ",total_mark)
print("Percent: ",total_percentage)
print("Grade: ",total_grade)