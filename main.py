
total_spaces = 10

occupied_spaces = 6

available_spaces = total_spaces - occupied_spaces

occupancy_rate = (occupied_spaces / total_spaces) * 100

print("\n===== SMART PARKING =====")

print(f"Total spaces: {total_spaces}")
print(f"Occupied: {occupied_spaces}")
print(f"Available: {available_spaces}")
print(f"Occupancy: {occupancy_rate:.1f}%")

if available_spaces > 0:
    print("There are available parking spaces!")
else:
    print("Parking is full!")
