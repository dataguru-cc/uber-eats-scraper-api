# Uber Eats Scraper API

Scrape Uber Eats with a JSON API. This repo has working Python examples for DataGuru's Uber Eats scraper APIs: Uber Eats Restaurant Details and Uber Eats Restaurant Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Uber Eats APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Uber Eats Restaurant Details](#uber-eats-restaurant-details) | Get an Uber Eats restaurant from its URL, including cuisines, rating and review count, price level, address and coordinates, phone, opening hours, ordering status, dining modes, photos, the full menu with prices, descriptions and photos, and recent reviews. | $0.0022 | [https://dataguru.cc/apis/ubereats-restaurant-details/](https://dataguru.cc/apis/ubereats-restaurant-details/) |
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
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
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
  "store_id": "1234567890",
  "name": "string",
  "url": "https://example.com/...",
  "rating": 0.0,
  "review_count": 0,
  "review_count_display": "string",
  "price_level": 0,
  "cuisines": [
    "string"
  ],
  "chain_name": "string",
  "address": {
    "full": "string",
    "street": "string",
    "city": "string",
    "state": "string",
    "postal_code": "string",
    "country": "string",
    "neighborhood": "string"
  },
  "latitude": 0.0,
  "longitude": 0.0,
  "phone": "string",
  "is_open": false,
  "is_orderable": false,
  "status_text": "string",
  "hours": [
    {
      "days": "string",
      "periods": [
        {
          "open": "string",
          "close": "string",
          "title": "string"
        }
      ]
    }
  ],
  "dining_modes": [
    "string"
  ],
  "currency": "USD",
  "image": "string",
  "images": [
    "string"
  ],
  "featured_items": [
    "string"
  ],
  "menu_item_count": 0,
  "menu": [
    {
      "name": "string",
      "items": [
        {
          "item_id": "1234567890",
          "name": "string",
          "description": "string",
          "price": 0.0,
          "price_text": "string",
          "section": "string",
          "image": "string",
          "sold_out": false,
          "available": false,
          "has_options": false
        }
      ]
    }
  ],
  "reviews": [
    {
      "author": "string",
      "date": "2026-01-01T12:00:00Z",
      "text": "string"
    }
  ],
  "time_taken": 0.0,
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
- Rate limit: 60 requests/minute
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
  "query": "string",
  "address": "string",
  "resolved_address": "string",
  "latitude": 0.0,
  "longitude": 0.0,
  "count": 0,
  "has_more": false,
  "time_taken": 0.0,
  "restaurants": [
    {
      "position": 0,
      "store_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "rating": 0.0,
      "review_count": 0,
      "review_count_display": "string",
      "eta_min_minutes": 0,
      "eta_max_minutes": 0,
      "eta_text": "string",
      "is_open": false,
      "badges": [
        "string"
      ],
      "latitude": 0.0,
      "longitude": 0.0,
      "image": "string",
      "matching_items": [
        {
          "name": "string",
          "price": 0.0,
          "image": "string"
        }
      ]
    }
  ],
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
