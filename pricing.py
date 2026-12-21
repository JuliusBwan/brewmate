# BrewMate Ltd — Pricing Toolkit 
# Chapter 4: the logic gets a home. DRY, single-responsibility, pure core.
from decimal import Decimal, ROUND_HALF_UP

STANDARD_VAT = Decimal("0.20") #UK Standard rate ---- one authoritative home
PENNY = Decimal("0.01")

def to_pennies(amount):
    """Round to the penny, HALF_UP. Marcus's house rule, one home."""
    return amount.quantize(PENNY, rounding=ROUND_HALF_UP)

def calculate_vat(price, vat_rate = STANDARD_VAT):
    """VAT on a price. Pure: inputs in, answer out, touches nothing."""
    return to_pennies(price * vat_rate)

def calculate_total(price, vat_rate = STANDARD_VAT):
    """Price including VAT."""
    return price + calculate_vat(price, vat_rate)

def format_quote_line(name, price, vat_rate = STANDARD_VAT):
    """Presentation only — the ONLY function here allowed near a human."""
    vat = calculate_vat(price, vat_rate)
    total = calculate_total(price, vat_rate)
    return f"{name: <14}£{price:>9} VAT £{vat:>8} Total £{total:>9}"

def calculate_deposit(price, deposit_rate = Decimal("0.25")):
    return calculate_total(price, STANDARD_VAT ) * deposit_rate

# --- Presentation layer: the callers decide what to show --- 
print("BREWMATE PRICE SHEET")
print(format_quote_line("Piccolo", Decimal("450.00")))      
print(format_quote_line("Mezzo", Decimal("1200.00")))     
print(format_quote_line("Grande", Decimal("2800.00")))      
print(format_quote_line("Starter", Decimal("49.00"))) 
print(format_quote_line("Professional", Decimal("129.00"))) 
print(format_quote_line("Enterprise",   Decimal("299.00"))) 
print(format_quote_line("Charity deal", Decimal("1200.00"), Decimal("0")))  # Sarah's zero-VAT ]