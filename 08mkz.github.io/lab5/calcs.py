def consult(hours, client):
    total = hours * 15000
    if client == "студент":
        return total * 0.5
    return total