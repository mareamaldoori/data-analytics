# Maream Aldoori
# Data Analytics

import math

people = int(input("Enter the number of tourists: "))

seats_per_van = 15
rental_price = 250

vans = math.ceil(people / seats_per_van)
total_cost = vans * rental_price
cost_per_person = math.ceil(total_cost / people * 100) / 100

print(f"Vans needed: {vans}")
print(f"Total rental cost: ${total_cost: .2f}")
print(f"Cost per person: ${cost_per_person: .2f}")