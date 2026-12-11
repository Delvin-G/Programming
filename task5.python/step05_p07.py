def calculate_tip(bill, percent):
    return bill * (percent/100)

bill_amount = float(input("Bill Amount: "))
tip_percent = int(input("Tip Percent: "))

tip = calculate_tip(bill_amount, tip_percent )
total = bill_amount + tip

print(f"Tip: ${tip:.2f}")
print(f"Total: ${total:.2f}")