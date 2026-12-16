
def get_price(dish):
    prices = {
        "dosa": 40,
        "idli": 10,
        "pongal": 35
    }

    return prices.get(dish.lower(), "Price not available")


result = get_price("dosa")

print(result)
