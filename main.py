def bill_amount(total: float ,percentage : float ,people : int):
    tip = total * (percentage / 100)
    amount = total + tip
    return round(amount / people,2)

print(bill_amount(9059,20,100))
print(bill_amount(1000, 10, 4))
print(bill_amount(500, 20, 3))
