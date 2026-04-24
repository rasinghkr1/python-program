tax_rate = 0.18
def calculate_price(price):
    return price + (price * tax_rate)

print(calculate_price(1000))