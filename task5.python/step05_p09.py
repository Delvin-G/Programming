



def calculate_area(width, height):
    return width * height

def calculate_perimeter(width, height):
   return 2 * (width + height)


w = float(input("Width: "))
h = float(input("Height: "))

area = calculate_area(w, h)
perimeter = calculate_perimeter(w, h)

print(f"Area: {area}")
print(f"Perimeter: {perimeter}")

