
total_spaces = 10

occupied_spaces = int(input("Enter occupied spaces: "))

if occupied_spaces < 0 or occupied_spaces > total_spaces:
    print("Invalid number!")
else:
    available_spaces = total_spaces - occupied_spaces

    print("\n===== SMART PARKING =====")
    print("Total:", total_spaces)
    print("Occupied:", occupied_spaces)
    print("Available:", available_spaces)

    if available_spaces > 0:
        print("Parking is available!")
    else:
        print("Parking is full!")
