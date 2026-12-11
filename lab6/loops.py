def fee(amount):
    result = amount * 0.01
    if result < 2000:
        return 2000
    return result

for amount in range(100000, 1000001, 100000):
    print(amount, fee(amount))

try:
    debt = int(input("Сумма долга: "))
    payment = int(input("Платёж в месяц: "))
    month = 0
    while debt > 0:
        month += 1
        debt -= payment
        if debt < 0:
            debt = 0
        print(f"Месяц {month} осталось {debt}")
    print(f"Выплачено за {month} мес.")
except ValueError:
    print("Нужно ввести число")

count = 0
total = 0
max_fine = 0

while True:
    try:
        fine_amount = int(input("Сумма штрафа: "))
    except ValueError:
        print("Нужно ввести число")
        continue
    if fine_amount == 0:
        break
    count += 1
    total += fine_amount
    if fine_amount > max_fine:
        max_fine = fine_amount

print(f"Штрафов: {count}")
print(f"Сумма: {total}")
print(f"Наибольший: {max_fine}")