
import requests

try:
    resp = requests.get(
        "https://en.wikipedia.org/w/api.php",
        params={
            "action": "query",
            "list": "search",
            "srsearch": "dosa",
            "format": "json"
        },
        headers={"User-Agent": "TiffinShopLearningBot/1.0"},
        timeout=15
    )

    print("Status code:", resp.status_code)

    resp.raise_for_status()

    data = resp.json()

    print("Wikipedia result:", data["query"]["search"][0]["title"])

except Exception as e:
    print("Error:", repr(e))
