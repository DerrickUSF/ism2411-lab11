# Reflection 1:
# I would use .get() for optional customer information, such as a phone
# number, because it can return a default when the information is missing.
# I would use brackets for required fields so missing data raises an error.
# Reflection 2:
# Grouping sales by region reminds me of a pivot table or SUMIF in Excel.
# Python can repeat the same process automatically on large datasets
# without having to manually update formulas or rebuild a summary.

# Exercise 1 - One customer
print('Exercise 1')
customer = {'name': 'Alice', 'email': 'alice@example.com',
            'tier': 'gold', 'ytd_spend': 1200}
print(customer['name'])
print(customer['email'])
print(customer['tier'])
print(customer['ytd_spend'])
print(customer)

# Exercise 2 - Update and add
print('\nExercise 2')
customer['phone'] = '555-0100'
print(customer)
customer['tier'] = 'platinum'
print(customer)
del customer['email']
print(customer)

# Exercise 3 - Safe lookup
print('\nExercise 3')
print(customer.get('email', 'no email on file'))
try:
    print(customer['email'])
except KeyError as error:
    print('KeyError:', error)

# Exercise 4 - Iterate
print('\nExercise 4')
for key, value in customer.items():
    print(f'{key}: {value}')
# .items() gives both keys and values; looping directly gives only keys.
for key in customer:
    print(key)

# Exercise 5 - Lookup table
print('\nExercise 5')
tier_discounts = {'bronze': 0, 'silver': .05, 'gold': .10, 'platinum': .15}
rate = tier_discounts.get(customer['tier'], 0)
final_price = 200 * (1 - rate)
print(f"Tier: {customer['tier']} | Discount: {rate:.0%} | Final price: ${final_price:.2f}")

# Exercise 6 - List of dictionaries
print('\nExercise 6')
customers = [customer,
             {'name': 'Bob', 'email': 'bob@example.com', 'tier': 'silver', 'ytd_spend': 500},
             {'name': 'Carla', 'email': 'carla@example.com', 'tier': 'gold', 'ytd_spend': 900}]
for person in customers:
    discount = 300 * tier_discounts.get(person['tier'], 0)
    print(f"{person['name']} | {person['tier']} | Discount: ${discount:.2f}")

# Exercise 7 - Nested catalog
print('\nExercise 7')
catalog = {'Widget A': {'price': 9.99, 'stock': 150},
           'Gadget C': {'price': 49.99, 'stock': 8}}
for name, details in catalog.items():
    if details['stock'] < 20:
        print(f"LOW STOCK: {name} ({details['stock']} left)")

# Exercise 8 - Sales by region
print('\nExercise 8')
transactions = [{'region': 'South', 'amount': 300},
                {'region': 'North', 'amount': 150},
                {'region': 'South', 'amount': 200}]
summary = {}
for transaction in transactions:
    region = transaction['region']
    summary[region] = summary.get(region, 0) + transaction['amount']
for region in sorted(summary):
    print(f'{region}: {summary[region]}')
