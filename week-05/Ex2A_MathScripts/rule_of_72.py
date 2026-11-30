# Maream Aldoori
# Data Analytics

savings = 1000
interest_rate = 0.06

years = 72 / (interest_rate * 100)
doubled_balance = savings * 2

print ("Your current savings is $" + format(savings, ".2f"))

print("At a " + format(interest_rate, ".0%") + " interest rate, your savings account will be worth $" + format(doubled_balance, ".2f") +" in " +format(years, ".2f") + " years")