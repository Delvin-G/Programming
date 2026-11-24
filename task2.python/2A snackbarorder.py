# Name: Delvin Gandhi
# Date : 11/13/26
# Program Name: SoftEng1
# Desc : Step 2 tasks Python

#constants
TAX_RATE = 0.07

#input
customer_name = input("Customer name: ")
item = input("Item: ")
price = float(input("Price: "))
quantity = int(input("Quantity: "))
print()

#processing
subtotal = price * quantity
tax = subtotal * TAX_RATE
total = subtotal + tax

#output
print(f"\n--- Receipt for {customer_name} ---")
print(f"{'Item:':<11}{item}")
print(f"{'Quantity:':<11}{quantity}")
print(f"{'Subtotal:':<11}${subtotal:.2f}")
print(f"{'Tax:':<11}${tax:.2f}")
print(f"{'Total:':<11}${total:.2f}")
