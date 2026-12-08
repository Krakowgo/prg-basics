# Weekly expenses for different categories
# [Food, Transport, Utilities]
monthly_expenses = [
    [200, 50, 100],  # Week 1
    [180, 60, 110],  # Week 2
    [220, 55, 105],  # Week 3
    [210, 65, 95]    # Week 4
]


week_one = sum(monthly_expenses[0])
week_two = sum(monthly_expenses[1])
week_three = sum(monthly_expenses[2])
week_four = sum(monthly_expenses[3])

# Calculates expenses
# Use loop statements



food = 0
transport = 0
utilities = 0
for week in monthly_expenses:
    food += week[0]
    transport += week[1]
    utilities += week[2]

total = food + transport+ utilities

# Print expenses
print('MONTHLY EXPENSES')
print('----------------')
print(f'Food: {food}')
print(f'Transport: {transport}')
print(f'Utilities: {utilities}')
print(f'Week 1: {week_one}')
print(f'Week 2: {week_two}')
print(f'Week 3: {week_three}')
print(f'Week 4: {week_four}')
print('---------------')
print(f'TOTAL: {total}')