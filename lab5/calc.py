def fee(amount):
    duty = amount * 0.01
    if duty < 2000:
        return 2000
    return duty