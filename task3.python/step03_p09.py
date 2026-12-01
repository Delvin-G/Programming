FREE_SHIPPING_MIN = 50.00
SHIPPING_COST = 5.99
GIFT_WRAP_COST = 3.00

total = float(input("Order total: "))
gift_wrap = input("Gift wrap? (y/n): ")

if total < FREE_SHIPPING_MIN:
    total = total + SHIPPING_COST

if gift_wrap.lower() == "y":
    total = total + GIFT_WRAP_COST

print(f"Final total: ${total:.2f}")
