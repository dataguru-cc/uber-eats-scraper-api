"""Uber Eats scraper API: DataGuru Python SDK example.

Runs DataGuru's Uber Eats APIs and prints the JSON they return:
  - Uber Eats Restaurant Details: $0.0022 per successful request ($2.20 per 1,000)
  - Uber Eats Restaurant Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py ubereats-restaurant-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def ubereats_restaurant_details(dg):
    """Uber Eats Restaurant Details: Get an Uber Eats restaurant from its URL, including cuisines, rating and review count, price level, address and coordinates, phone, opening hours, ordering status, dining modes, photos, the full menu with prices, descriptions and photos, and recent reviews."""
    return dg.call(
        "ubereats-restaurant-details",
        restaurant_url="https://www.ubereats.com/store/hinodeya-ramen-union-square/UnHxySs5TfWIbyv1PN0jxw",
    )


def ubereats_restaurant_search(dg):
    """Uber Eats Restaurant Search: Search Uber Eats restaurants and shops for a cuisine, dish or name at a US address or city, with ratings, review counts, delivery time estimates, open status, badges, coordinates and images."""
    return dg.call(
        "ubereats-restaurant-search",
        address="1 Market St, San Francisco, CA",
        query="pizza",
    )


EXAMPLES = {
    "ubereats-restaurant-details": ubereats_restaurant_details,
    "ubereats-restaurant-search": ubereats_restaurant_search,
}
DEFAULT = ['ubereats-restaurant-details', 'ubereats-restaurant-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
