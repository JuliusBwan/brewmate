orders = [{"Jake":100}, {"Racheal":10}, {"Ake":100}, {"Raeal":10}, {"Jake":100}, {"Racheal":10}]

customer_orders = {}

for customer, total in orders:
    if customer not in customer_orders:
        customer_orders[customer] = []

    customer_orders[customer].append(total)