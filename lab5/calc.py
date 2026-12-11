def fee(amount):
    result = amount * 0.01
    if result < 2000:
        return 2000
    return result

def consult(hours, client):
    cost = hours * 15000
    if client == "студент":
        return cost * 0.5
    return cost

def fine(speed, limit):
    over = speed - limit
    if over <= 10:
        return 0
    elif over <= 20:
        return 15000
    else:
        return 40000
print(fee(500000))
print(fee(100000))
print(consult(2, "студент"))
print(consult(2, "компания"))
print(fine(65, 60))
print(fine(75, 60))
print(fine(90, 60))

def contract(pages, urgent):
    price = pages * 5000
    if urgent == "да":
        return price * 1.5
    return price

print("1 госпошлина, 2 консультация, 3 штраф за скорость, 4 составление договора")

try:
    choice = int(input("Что считаем? "))
    if choice == 1:
        amount = int(input("Сумма иска: "))
        print("Госпошлина:", fee(amount))
    elif choice == 2:
        hours = int(input("Часы консультации: "))
        client = input("Тип клиента (студент/компания): ")
        print("Стоимость консультации:", consult(hours, client))
    elif choice == 3:
        speed = int(input("Скорость: "))
        limit = int(input("Ограничение: "))
        print("Штраф:", fine(speed, limit))
    elif choice == 4:
        pages = int(input("Количество страниц: "))
        urgent = input("Срочно (да/нет): ")
        print("Стоимость договора:", contract(pages, urgent))
    else:
        print("Нет такого пункта")
except ValueError:
    print("Нужно ввести число")