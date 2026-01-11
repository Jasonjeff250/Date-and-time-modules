from datetime import datetime
#Show the current date and time
now = datetime.now()
print("Trip Calculation Date & Time:", now.strftime("%d-%Y-%m %H:%M:%S"))
print("\n=== Trip Expenditure Calculator ===")
#Input expenses
hotel_cost_per_day = float(input("Enter hotel cost per day:"))
num_days = int(input("Enter number of days of stay:"))
plane_cost = float(input("Enter plane ticket cost:"))
vehicle_cost_per_day = float(input("Enter vehicle rental cost per day:"))
vehicle_rental_days = int(input("Enter number of vehicle rental days:"))
#Calculate totals
total_hotel = hotel_cost_per_day * num_days
total_vehicle = vehicle_cost_per_day * vehicle_rental_days
total_trip = total_hotel + plane_cost + total_vehicle
#Display results
print("\n=== Trip Cost Summary ===")
print("Hotel: $", total_hotel)
print("Plane: $", plane_cost)
print("Vehicle:$", total_vehicle)
print("Total Trip Cost: $", total_trip)