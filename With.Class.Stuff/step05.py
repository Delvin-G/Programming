def calculate_total(price, quantity):
    """
    put ur doc string here
    
    """
    return price * quantity

def main():
    """Purpose: run the program. Parameter: none Returns: """
    # Input
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
    #Processing
    total = calculate_total(price, quantity)
    # Output
    print(f"Total: ${total:.2f}")

# Start the program
if __name__ == "__main__":
    main()