def calculate_fare(distance):
    base_fare = 50
    distance_fare = 10 * distance
    return base_fare + distance_fare
def total_fares(trips):
    total = 0
    for i, d in enumerate(trips, start=1):
        fare = calculate_fare(d)
        print(f"Trip {i}: ${fare}")
        total += fare
    print("Total Fare:", f"${total}")

trips = list(map(int, input("Enter trip distances (in km): ").split()))
total_fares(trips)
