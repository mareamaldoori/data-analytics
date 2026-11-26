# Maream Aldoori
# Data Analytics

# Define known values - Assets
house_value = 825000.00
gold_value = 48644.44
saving_account_value = 150000.00

# Define known values - Debts
mortgage_value = 180000.00
credit_card_value = 2500.00
student_loan_value = 3000.00

# Calculate total assets
total_assets = house_value + gold_value + saving_account_value
print("Your total assets are: $" + format(total_assets, ",.2f"))

# Calculate total debts
total_debts = mortgage_value + credit_card_value + student_loan_value
print("Your total debts are: $" + format(total_debts, ",.2f"))

# Calculate net worth
net_worth = total_assets - total_debts
print("Your net worth is: $" + format(net_worth, ",.2f"))