sum = 0

for i in range(3):
    grade = int(input("Grade: "))
    sum = sum + grade
print(round(sum/3, 2))