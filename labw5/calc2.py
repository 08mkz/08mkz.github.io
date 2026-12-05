def consult(hours, client):
    total = hours * 15000
    if client == "студент":
        return total * 0.5
    return total

print(consult(2, "студент"))
print(consult(2, "компания"))


def fine(speed, limit):
    diff = speed - limit
    if diff <= 10:
        return 0
    elif diff <= 20:
        return 15000
    else:
        return 40000