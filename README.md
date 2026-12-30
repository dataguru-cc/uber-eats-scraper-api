# Uber Eats Scraper API

Scrape Uber Eats with a JSON API. This repo has working Python examples for DataGuru's Uber Eats scraper APIs: Uber Eats Restaurant Details and Uber Eats Restaurant Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Uber Eats APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Uber Eats Restaurant Details](#uber-eats-restaurant-details) | Get an Uber Eats restaurant from its URL, including cuisines, rating and review count, price level, address and coordinates, phone, opening hours, ordering status, dining modes, photos, the full menu with prices, descriptions and photos, and recent reviews. | $0.0012 | [https://dataguru.cc/apis/ubereats-restaurant-details/](https://dataguru.cc/apis/ubereats-restaurant-details/) |
| [Uber Eats Restaurant Search](#uber-eats-restaurant-search) | Search Uber Eats restaurants and shops for a cuisine, dish or name at a US address or city, with ratings, review counts, delivery time estimates, open status, badges, coordinates and images. | $0.0012 | [https://dataguru.cc/apis/ubereats-restaurant-search/](https://dataguru.cc/apis/ubereats-restaurant-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/uber-eats-scraper-api.git
cd uber-eats-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py ubereats-restaurant-details
```

## Examples

Every example covers all 2 Uber Eats APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O uber-eats.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Uber Eats Restaurant Details

Get an Uber Eats restaurant from its URL, including cuisines, rating and review count, price level, address and coordinates, phone, opening hours, ordering status, dining modes, photos, the full menu with prices, descriptions and photos, and recent reviews.

- Endpoint: `POST https://api.dataguru.cc/api/v1/ubereats/restaurants/details`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/ubereats-restaurant-details/
- Documentation: https://dataguru.cc/documentation/ubereats-restaurant-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `restaurant_url` | string | yes | Full Uber Eats store URL (e.g. https://www.ubereats.com/store/hinodeya-ramen-union-square/UnHxySs5TfWIbyv1PN0jxw). |

**Response fields:** `store_id`, `name`, `url`, `rating`, `review_count`, `review_count_display`, `price_level`, `cuisines`, `chain_name`, `address`, `latitude`, `longitude`, `phone`, `is_open`, `is_orderable`, `status_text`, `hours`, `dining_modes`, `currency`, `image`, `images`, `featured_items`, `menu_item_count`, `menu`, `reviews`, `time_taken`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/ubereats/restaurants/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"restaurant_url": "https://www.ubereats.com/store/hinodeya-ramen-union-square/UnHxySs5TfWIbyv1PN0jxw"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "store_id": "5271f1c9-2b39-4df5-886f-2bf53cdd23c7",
  "name": "Hinodeya Ramen Union Square",
  "url": "https://www.ubereats.com/store/hinodeya-ramen-union-square/UnHxySs5TfWIbyv1PN0jxw",
  "rating": 4.69,
  "review_count": 3000,
  "review_count_display": "3,000+",
  "price_level": null,
  "cuisines": [
    "Ramen",
    "Japanese",
    "Comfort Food",
    "Alcohol"
  ],
  "chain_name": "hinodeya ramen bar",
  "address": {
    "full": "219 O'Farrell Street, San Francisco, CA 94102",
    "street": "219 O'Farrell Street",
    "city": "San Francisco",
    "state": "CA",
    "postal_code": "94102",
    "country": "US",
    "neighborhood": "union-square-san-francisco-ca"
  },
  "latitude": 37.7864627,
  "longitude": -122.408477,
  "phone": "+1 555-0100",
  "is_open": true,
  "is_orderable": true,
  "status_text": "Opens 10:00 AM",
  "hours": [
    {
      "days": "Sunday - Thursday",
      "periods": [
        {
          "open": "10:00",
          "close": "01:30",
          "title": ""
        }
      ]
    },
    {
      "days": "Friday - Saturday",
      "periods": [
        {
          "open": "10:00",
          "close": "03:30",
          "title": ""
        }
      ]
    }
  ],
  "dining_modes": [
    "DELIVERY",
    "PICKUP"
  ],
  "currency": "USD",
  "image": "https://tb-static.uber.com/prod/image-proc/processed_images/f84eb55c16caf093616edee940c86b6f/3d6a90d5a1201fa9b18624b830505f40.jpeg",
  "images": [
    "https://tb-static.uber.com/prod/image-proc/processed_images/f84eb55c16caf093616edee940c86b6f/811141f8f192e16f7ae3ad5ab7d1de57.jpeg",
    "https://tb-static.uber.com/prod/image-proc/processed_images/f84eb55c16caf093616edee940c86b6f/e2547b97411a0fc403ec67ec324fe9e5.jpeg",
    "https://tb-static.uber.com/prod/image-proc/processed_images/f84eb55c16caf093616edee940c86b6f/af9ffb4e8dc417d7a0ead088a326b27b.jpeg",
    "https://tb-static.uber.com/prod/image-proc/processed_images/f84eb55c16caf093616edee940c86b6f/0a6dd7f0d0c3e12d43151296ac7703ef.jpeg",
    "https://tb-static.uber.com/prod/image-proc/processed_images/f84eb55c16caf093616edee940c86b6f/3d6a90d5a1201fa9b18624b830505f40.jpeg"
  ],
  "featured_items": [
    "Hinodeya Ramen (House Ramen)",
    "Spicy Miso Ramen",
    "Crispy Chicken Karaage",
    "Spicy Miso Butter Corn Ramen",
    "Creamy Ramen (Vegan)"
  ],
  "menu_item_count": 61,
  "menu": [
    {
      "name": "Ramen",
      "items": [
        {
          "item_id": "68b86d8a-7b33-50cc-81d6-81b4c0ddbb39",
          "name": "UMAMI Tonkatsu Dashi Ramen",
          "description": "Deep umami dashi and creamy butter blend into a bold, savory broth, topped with crispy Japanese pork cutlet for the perfect balance of richness and texture. Finished with fresh toppings for a truly satisfying bowl.",
          "price": 31.05,
          "price_text": "$31.05",
          "section": "Ramen",
          "image": "https://tb-static.uber.com/prod/image-proc/processed_images/4b4621d0840843a2fde3f1b6b2273f22/c67fc65e9b4e16a553eb7574fba090f1.jpeg",
          "sold_out": false,
          "available": true,
          "has_options": true
        },
        {
          "item_id": "5c7b854c-9904-5b4e-b36e-a549929f5599",
          "name": "Chicken UMAMI Ramen",
          "description": "A light yet rich soy sauce ramen made with carefully selected clear chicken broth and Hinodeya’s secret soup stock recipe handed down for four generations\nWheat noodles, Chashu chicken, Menma (bamboo shoots), Ajitsuke tamago (marinated soft-boiled egg), Nori seaweed, Baby spinach, Green onion, Shiitake Mushroom, Sesame seeds, Chili strings",
          "price": 28.75,
          "price_text": "$28.75",
          "section": "Ramen",
          "image": "https://tb-static.uber.com/prod/image-proc/processed_images/28e659759cfb051d239d51fb871b78af/c67fc65e9b4e16a553eb7574fba090f1.jpeg",
          "sold_out": false,
          "available": true,
          "has_options": true
        }
      ]
    },
    {
      "name": "Appetizer",
      "items": [
        {
          "item_id": "5b2bc632-f73c-5eb3-830a-3bfead53cf59",
          "name": "Spicy Tonkatsu",
          "description": "Japanese Style Pork Cutlet Topped served w/ Okonomi sauce & Spicy Mayonnaise",
          "price": 14.95,
          "price_text": "$14.95",
          "section": "Appetizer",
          "image": "https://tb-static.uber.com/prod/image-proc/processed_images/ea0aad1f08b91e8a63262b169fc42384/c67fc65e9b4e16a553eb7574fba090f1.jpeg",
          "sold_out": false,
          "available": true,
          "has_options": true
        },
        {
          "item_id": "1f546577-51ed-5b5b-8d4c-36429d56b439",
          "name": "Crispy Chicken Karaage",
          "description": "Japanese style savory fried chicken with black pepper. Served with matcha salt.",
          "price": 12.65,
          "price_text": "$12.65",
          "section": "Appetizer",
          "image": "https://tb-static.uber.com/prod/image-proc/processed_images/e4ee596fff32f13421a6aa9193843e3a/c67fc65e9b4e16a553eb7574fba090f1.jpeg",
          "sold_out": false,
          "available": true,
          "has_options": false
        }
      ]
    },
    {
      "name": "Extra",
      "items": [
        {
          "item_id": "1fb7845d-6a67-5588-b9bc-4e8b30fa8657",
          "name": "Tabera (Grande)",
          "description": "16 ounce container filled to the rim with your favorite fried garlic and onion condiment with chili oil!!",
          "price": 11.5,
          "price_text": "$11.50",
          "section": "Extra",
          "image": "https://tb-static.uber.com/prod/image-proc/processed_images/8df9d21e11bb558643ecc3e5ed5ccf88/c67fc65e9b4e16a553eb7574fba090f1.jpeg",
          "sold_out": false,
          "available": true,
          "has_options": false
        },
        {
          "item_id": "d1a9d344-3954-5621-93d8-dd329a1183e0",
          "name": "Chashu Chicken (3 pcs)",
          "description": "3 pieces of sous vide chicken breast. Gluten-free.",
          "price": 6.9,
          "price_text": "$6.90",
          "section": "Extra",
          "image": "https://tb-static.uber.com/prod/image-proc/processed_images/5aaf1c1c48c601daef96438bd0a5802a/c67fc65e9b4e16a553eb7574fba090f1.jpeg",
          "sold_out": false,
          "available": true,
          "has_options": false
        }
      ]
    }
  ],
  "reviews": [
    {
      "author": "Ansh P.",
      "date": "2023-10-07",
      "text": "High quality Ramen. I maxed the spice level to 10 and it was very hot but still very flavorful. Excellent add on options at a reasonable price. I went with extra Chashu, Green Onions, Shiitake mushrooms and Kale which complemented each other and the base broth and noodles very well."
    },
    {
      "author": "Ashley F.",
      "date": "2026-10-19",
      "text": "Wow fantastic packaging for delivery. I actually got to enjoy my entire soup! (which is sadly not always the case for delivery). They even wrapped my soda in a napkin so the soup didn’t make it warm. Now this is phenomenal service!"
    },
    {
      "author": "Kaitlyn J.",
      "date": "2024-07-14",
      "text": "Utensils weren’t in the bag but other than that it was wonderful! I love that the ingredients of the ramen were separated so the noodles weren’t soggy after arrival."
    }
  ],
  "time_taken": 1.4,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Uber Eats Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Uber Eats Restaurant Search

Search Uber Eats restaurants and shops for a cuisine, dish or name at a US address or city, with ratings, review counts, delivery time estimates, open status, badges, coordinates and images.

- Endpoint: `POST https://api.dataguru.cc/api/v1/ubereats/restaurants/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/ubereats-restaurant-search/
- Documentation: https://dataguru.cc/documentation/ubereats-restaurant-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `address` | string | yes | US delivery address or city, e.g. "1 Market St, San Francisco, CA" or "Austin, TX". Coordinates ("30.2672,-97.7431") and Uber Eats feed URLs also work. |
| `limit` | integer | no | Maximum number of restaurants to return (1-50). Default: `50`. |
| `query` | string | yes | Cuisine, dish or restaurant name, e.g. "pizza", "sushi" or "Chipotle". |

**Response fields:** `query`, `address`, `resolved_address`, `latitude`, `longitude`, `count`, `has_more`, `time_taken`, `restaurants`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/ubereats/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"address": "1 Market St, San Francisco, CA", "query": "pizza"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "pizza",
  "address": "1 Market St, San Francisco, CA",
  "resolved_address": "1 Market St, San Francisco, CA 94105, USA",
  "latitude": 37.7937454,
  "longitude": -122.3951532,
  "count": 50,
  "has_more": true,
  "restaurants": [
    {
      "store_id": "4842e6fb-3666-4b5c-9551-ea2f78c4c497",
      "name": "Cali's Sports Bar & Kitchen",
      "url": "https://www.ubereats.com/store/calis-sports-bar-%26-kitchen/SELm-zZmS1yVUeoveMTElw",
      "rating": 4.46,
      "review_count": 22,
      "review_count_display": "22",
      "eta_min_minutes": 43,
      "eta_max_minutes": 73,
      "eta_text": "Delivered in 43 to 73 min",
      "is_open": true,
      "badges": [
        "Great value"
      ],
      "latitude": 37.8675,
      "longitude": -122.2588,
      "image": "https://tb-static.uber.com/prod/image-proc/processed_images/bd03e29be517a5eca7683e43dc8becf9/cc592037c936600295e9961933037e19.jpeg",
      "matching_items": [],
      "position": 12
    },
    {
      "store_id": "ff362c73-28e8-5ed7-aa67-fd01465db90d",
      "name": "Safeway",
      "url": "https://www.ubereats.com/store/safeway-15-marina-blvd/_zYscyjoXteqZ_0BRl25DQ",
      "rating": 4.8,
      "review_count": 6000,
      "review_count_display": "6,000+",
      "eta_min_minutes": 49,
      "eta_max_minutes": 88,
      "eta_text": "6:01AM",
      "is_open": true,
      "badges": [
        "Benefits eligible",
        "SNAP"
      ],
      "latitude": 37.8047,
      "longitude": -122.433,
      "image": "https://tb-static.uber.com/prod/image-proc/processed_images/e35beae6427b90620baf0d39b20ba80c/8dc943a74b6bb40c68ebe46123465da2.jpeg",
      "matching_items": [],
      "position": 18
    },
    {
      "store_id": "df016065-47db-5fae-80d0-d5ac4989da71",
      "name": "The Posh Bagel",
      "url": "https://www.ubereats.com/store/the-posh-bagel/3wFgZUfbX66A0NWsSYnacQ",
      "rating": 4.75,
      "review_count": 4,
      "review_count_display": "4",
      "eta_min_minutes": 43,
      "eta_max_minutes": 72,
      "eta_text": "",
      "is_open": true,
      "badges": [
        "14.4 mi",
        "New",
        "Great value"
      ],
      "latitude": 37.5861,
      "longitude": -122.3652,
      "image": "https://tb-static.uber.com/prod/image-proc/processed_images/357d3e7ada16c5d1971b186a644fca9f/3d6a90d5a1201fa9b18624b830505f40.jpeg",
      "matching_items": [],
      "position": 22
    }
  ],
  "time_taken": 2.64,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Uber Eats Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
