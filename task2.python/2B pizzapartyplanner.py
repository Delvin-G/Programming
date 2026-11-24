# Name: Delvin Gandhi
# Date : 11/13/26
# Program Name: SoftEng1
# Desc : Step 2 tasks Python

#constants
SLICES_PER_PIZZA = 8
PIZZA_PRICE = 12.99
SLICE_PRICE = 2.25

host_name = input("Host name: ")
people = int(input("Number of people: "))
slices_per_person = int(input("Slices per person: " ))

#multiplication
total_slices = people * slices_per_person
whole_pizzas = total_slices // SLICES_PER_PIZZA
extra_slices = total_slices % SLICES_PER_PIZZA
total_cost = (whole_pizzas * PIZZA_PRICE) + (extra_slices * SLICE_PRICE)
cost_per_person = total_cost / people

print(f"\n=== Pizza Plan for {host_name}'s Party ===")
print(f"{'Slices needed:' :<17}{total_slices}")
print(f"{'Whole pizzas:' :<17}{whole_pizzas}")
print(f"{'Extras slices:' :<17}{extra_slices}")
print(f"{'Total cost:' :<17}${total_cost:.2f}")
print(f"{'Cost per person:' :<17}${cost_per_person:.2f}")
    
             





