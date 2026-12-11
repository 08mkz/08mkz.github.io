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

