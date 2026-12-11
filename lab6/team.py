import json

with open("../lab4/employees.json", encoding="utf-8") as f:
    employees = json.load(f)

for e in employees:
    print(e["name"], e["position"])

high_earners = []
for e in employees:
    if e["salary"] > 600000:
        high_earners.append(e["name"])

print(high_earners)
print(len(high_earners))

dept_counts = {}
for e in employees:
    dept_id = e["department_id"]
    dept_counts[dept_id] = dept_counts.get(dept_id, 0) + 1

print(dept_counts)

total_salary = 0
for e in employees:
    total_salary += e["salary"]

avg_salary = round(total_salary / len(employees))
print(f"Средняя зарплата: {avg_salary}")