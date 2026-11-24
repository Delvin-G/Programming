# Name: Delvin Gandhi
# Date : 11/13/26
# Program Name: SoftEng1
# Desc : Step 2 tasks Python

#constants
AVERAGE_SPEED = 55

#inputs
destination = input("Destination: ")
miles = float(input("Trip distance (miles): "))
mpg = float(input("Car's miles per gallon: "))
gas_price = float(input("Gas price per gallon: "))
people = int(input("People splitting the cost: "))

# Processing
gallons = miles / mpg
gas_cost = gallons * gas_price
cost_per_person = gas_cost / people
total_minutes = int(miles / AVERAGE_SPEED * 60)
hours = total_minutes // 60
leftover_minutes = total_minutes % 60
round_trip_gas = gas_cost * 2

#output
print(f"\n--- Road Trip to {destination} ---")
print(f"{'Distance: ' :<22}{miles:.1f} miles")
print(f"{'Gallons needed: ' :<22}{gallons:.1f}")
print(f"{'Gas Cost: ' :<22}${gas_cost:.2f}")
print(f"{'Cost Per Person: ' :<22}${cost_per_person:.2f}")
print(f"{'Round Trip Gas: ' :<22}${round_trip_gas:.2f}")
print(f"{f'Drive Time ({AVERAGE_SPEED} mph) : ' :<22}{hours} hr {leftover_minutes} min")
