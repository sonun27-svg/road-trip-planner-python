print("=== Road Trip Planner ===")

# Start and destination
start = input("Enter starting location: ")
end = input("Enter destination: ")

# Stops
stops = input("Enter any planned stops (separated by commas): ")

# Distance
distance = float(input("Enter total distance of the trip (in km): "))

# Average speed (for travel time calculation)
speed = float(input("Enter your average speed (km/hr): "))

# Fuel efficiency and cost
mileage = float(input("Enter your vehicle mileage (km per liter): "))
fuel_price = float(input("Enter fuel price per liter (₹): "))

# Calculations
travel_time = distance / speed
fuel_needed = distance / mileage
fuel_cost = fuel_needed * fuel_price

# Output summary
print("\n=== Trip Summary ===")
print(f"Starting Point: {start}")
print(f"Destination: {end}")
print(f"Stops: {stops}")
print(f"Total Distance: {distance} km")
print(f"Estimated Travel Time: {travel_time:.2f} hours")
print(f"Fuel Needed: {fuel_needed:.2f} liters")
print(f"Estimated Fuel Cost: ₹{fuel_cost:.2f}")

print("\nHave a safe journey!")
