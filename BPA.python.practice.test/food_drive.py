# Delvin Gandhi
# Python Practice Contest
# 12/11/26
# SoftEng1

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
MAX_CANS = 200
GOAL = 300

def get_cans(day):
    while True:
            try:
                cans = int(input(f"{day} cans (0-200): "))
                if 0 <= cans <= 200:
                    return cans
                print("Please enter 0 to 200.")
            except ValueError:
                print("Please enter 0 to 200.")
def calculate_total(cans):
    total = 0
    for count in cans:
            total += count
    return total  
def find_best_day(days, cans): 
     highest = cans(0)
     best_day = days(0)
     for index in range(1, len(cans)):
            if cans[index] > highest:
                highest = cans(index)
                best_day = days(index)
     return best_day, highest
     
