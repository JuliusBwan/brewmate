 #BreMate Ltd ---- Product Catalogue
#CHapter 6: one home for every product. Priya's tidy desk, in code.

from decimal import Decimal
from pricing import calculate_vat, calculate_total, format_quote_line  # Chapter 4, imported!

catalogue = [
    ("Piccolo", Decimal("450.00"), "machine"), ("Mezzo", Decimal("1200.00"), "machine"),
    ("Grande", Decimal("2800.00"), "machine"), ("Starter", Decimal("49.00"), "subscription"),
    ("Professional", Decimal("129.00"), "subscription"), ("Enterprise", Decimal("299.00"), "subscription"),
    ("Grande Duo", Decimal("4300.00"), "machine")
]

def print_price_sheet(products, heading):
    """Presentation only ---- Chapter 4's corralled edge, still corralled."""
    print(f"\n{heading}")

    for name, price, product_type in products:
        print(f" {name:<14}£{price:>9} (inc VAT{calculate_total(price):>9})")

def filter_by_type(products, wanted_type):
    """Chapter 5's filter pattern, promoted to a named, reusable function."""
    matches  = []
    
    for product in products:
        if product[2] == wanted_type:
            matches.append(product)
    return matches

def find_product(products, wanted_name):
    """Linear search: walk the list, checking every slot, until we hit or run out."""
    for product in products:
        if product[0] == wanted_name:
            return product
        return None                 #honest 'not found' ---- the caller must guard!

# ---- Marcus' sectioned price sheet ----
print_price_sheet(filter_by_type(catalogue, "machine"), "COFFEE MACHINES")
print_price_sheet(filter_by_type(catalogue, "subscription"), "SUBSCRIPTIONS (monthly)")

# ---- Sarah's lookup ----
result = find_product(catalogue, "Mezzo")
if result is None:                 #Chapter 5's guard ---- None bites, remember
    print("No such product")
else:
    name, price, _ = result
    print(f"\nFound:{name} at ${price} (£{calculate_total(price)} inc VAT)")


def average_price(products):
    total_price = 0
    for product in products:
        total_price += product[1]
    return total_price / len(products)

def most_expensive(products):
    most_expensive_products = []
    for product in products:
        if product[1] >= Decimal("450.00"):
            most_expensive_products.append(product)
    return most_expensive_products

#find the product (guard the miss!),
#run the quantity through evaluate_discount for the volume tier and cap
#price the result through the Chapter 4 toolkit,
#return a printable summary.


from discount_policy import evaluate_discount, STANDARD_VAT

def quote_order(product_name, quantity, extra_discount):
    found_pdt = find_product(catalogue, product_name)
    if found_pdt is None:
        return None
    else:
        pdt_name, pdt_price, pdt_type = found_pdt
        discount = evaluate_discount(quantity, extra_discount)
        discounted_price = pdt_price * (1 - discount)
        order_line = format_quote_line(pdt_name, discounted_price, STANDARD_VAT)
    return order_line