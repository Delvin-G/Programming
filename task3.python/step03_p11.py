DAILY_RATE = 0.25
MAX_FEE = 5.00

days = int(input("Days late: "))
fee = days * DAILY_RATE

if fee > MAX_FEE:
    fee = MAX_FEE

print(f"Late fee: ${fee:.2f}")
