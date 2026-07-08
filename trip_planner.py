print("="*40)
print("Road Trip Planner")
print("="*40)

#input from user

Destination = input("Destination: ")

Distance = float(input("Distance (in miles): "))

fuel_efficiency = float(input("Fuel Efficiency (in miles per gallon): "))

Gas_price = float(input("Gas Price (per gallon): "))

Number_of_nights = int(input("Number of Nights: "))

Hotel_price_per_night = float(input("Hotel Price (per night): "))

Food_budget_per_day = float(input("Food Budget (per day): "))

#Display trip summary

print("Destination: ", Destination)

print("Distance: ", Distance, "miles")

#Display cost breakdown

print("-"*40)

print("Cost Breakdown")
       
print("-"*40)

print("Fuel Cost: $",round((Distance / fuel_efficiency) * Gas_price,2))

print("Hotel Cost: $",round(Number_of_nights * Hotel_price_per_night,2))

print("Food Cost: $",round(Number_of_nights * Food_budget_per_day,2))

print("-"*40)

print("Total Trip Cost: $", round(((Distance / fuel_efficiency) * Gas_price) + (Number_of_nights * Hotel_price_per_night) + (Number_of_nights * Food_budget_per_day),2))











