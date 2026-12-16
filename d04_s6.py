
# Menu prices in rupees.
menu = {"idli": 10, "dosa": 40, "vada": 12}

# Look up a dish that is not on the menu.
price = menu.get("pizza")

# Print a friendly message when the price is missing.
print(price if price is not None else "Sorry, pizza is not on our menu.")
