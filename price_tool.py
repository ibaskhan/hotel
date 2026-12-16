from langchain.tools import tool


MENU = {"idli": 10, "dosa": 40, "vada": 12}


@tool
def get_price(dish: str) -> int:

 
    """Return the rupee price of one dish."""

    return MENU.get(dish.lower(), 0)


print(get_price.invoke({"dish": "dosa"}))
