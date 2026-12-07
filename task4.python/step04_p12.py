name = input("Player name: ")
points = int(input("Points scored: "))

bar = ""
for count in range(points):
    bar = bar + "*"

print(f"{name}: {bar}")