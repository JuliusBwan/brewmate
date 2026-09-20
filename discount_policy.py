#BrewMate Ltd ---- Discount Policy Engine
#Chapter 5: The system learns to say no. Fondly dedicated to Sarah.

from decimal import Decimal


MAX_TOTAL_DISCOUNT = Decimal("0.20") #the cap ---- one home, Priya's number
APPROVAL_THRESHOLD = Decimal("0.10") #extra discount above this --> Priya approves


def volume_discount(quantity):
    """Automatic tiered discount. Most generous tier first ---- order matters."""
    if quantity >= 25:
        return Decimal("0.15")
    if quantity >= 10:
        return Decimal("0.10")
    if quantity >= 5:
        return Decimal("0.05")
    return Decimal("0")


def evaluate_discount(quantity, extra_discount):
    """Apply the policy. Returns (final_discount, status) ---- never a silent surprise."""
    #Guards: Bounce the nonsense first flat and first
    if quantity is None or quantity < 1:
        return (Decimal("0"), "rejected: invalid quantity")
    if extra_discount is None or extra_discount < 0:
        return (Decimal("0"), "rejected: invalid discount")
    
    total = volume_discount(quantity) + extra_discount

    if total > MAX_TOTAL_DISCOUNT:
        return (MAX_TOTAL_DISCOUNT, "capped at 20% - excess rejected")
    if extra_discount > APPROVAL_THRESHOLD:
        return (total, "pending Priya approval")
    return (total, "auto-approved")

# ---- Sarah's greatest hits, replayed against the new policy ----

test_cases = [
    (1, Decimal("0.40")), #the golf club incident
    (12, Decimal("0.05")), #reasonable: 10% volume + 5% extra
    (30, Decimal("0.12")), #generous, would be 27%, meets the cap
    (5, Decimal("0")), #pure volume discount, no drama
    (0, Decimal("0.10")), #nonsesnse quantity 

    (4, Decimal("0.1")), 
    (5, Decimal("0.101"))
]


for quantity, extra in test_cases:
    final, status = evaluate_discount(quantity, extra)
    print(f"qty {quantity:>3}, extra {extra:>5} --> {final} [{status}]")


def price_order(quantity, unit_price, extra_discount):
    """Price a whole order line: discount first, then VAT, then round."""
    # Step 1 - subtotal before anything
    pre_VAT_total = unit_price * quantity

    # Step 2 — ask the policy engine what discount applies
    discount, status = evaluate_discount(quantity, extra_discount)
    discounted = to_pennies(pre_VAT_total * (1 - discount))

    # Step 3 & 4 — VAT on the discounted amount, already rounded by the toolkit
    vat = calculate_vat(discounted)
    total = discounted + vat

    return {"pre_VAT_total": pre_VAT_total, "discount": discount, "status": status, "discounted": discounted, "vat": vat, "total": total}

def quote_order(product_name, quantity, extra_discount):
    if product_name in None:
        print("No such product") 

