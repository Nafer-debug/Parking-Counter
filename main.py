
def calculate_parking(total_spaces, occupied_spaces):

    if total_spaces <= 0:
        raise ValueError("Total spaces must be positive")

    if occupied_spaces < 0 or occupied_spaces > total_spaces:
        raise ValueError("Invalid occupied spaces")

    available = total_spaces - occupied_spaces
    occupancy = (occupied_spaces / total_spaces) * 100

    return available, occupancy


if __name__ == "__main__":

    total = 10
    occupied = 6

    available, occupancy = calculate_parking(total, occupied)

    print("===== PARKING COUNTER =====")
    print("Total spaces:", total)
    print("Occupied spaces:", occupied)
    print("Available spaces:", available)
    print(f"Occupancy: {occupancy:.1f}%")
