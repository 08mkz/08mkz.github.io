def fee(amount):
    calculated = amount * 0.01
    if calculated < 2000:
        return 2000
    return calculated

print(fee(500000))
print(fee(100000))