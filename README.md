# Hotpads Rental Scraper n8n & Make Workflow Templates (MIT)

This repository provides three ready-to-import n8n workflows and three matching Make.com scenario blueprints for [Hotpads Rental Scraper](https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper) on RapidAPI. Each template calls `POST https://hotpads-rental-scraper.p.rapidapi.com/` with your `x-rapidapi-key` header and returns up to 20 structured US rental listings per request (39 fields per row) without a headless browser, proxy pool, or HotPads login.

- **API listing:** [Hotpads Rental Scraper on RapidAPI](https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper)
- **Endpoint:** `POST https://hotpads-rental-scraper.p.rapidapi.com/`
- **Companion MCP server:** [benthepythondev00/hotpads-rental-scraper-mcp](https://github.com/benthepythondev00/hotpads-rental-scraper-mcp)
- **License:** MIT (`LICENSE`)
- **Last verified:** 2026-12-24 (live HTTP 201 response, 5 Austin, TX apartments, 39 fields per listing)

## Included templates

| Template | n8n file | Make.com blueprint | What it automates |
|---|---|---|---|
| Newest Listings Watch | `workflows/n8n/hotpads-newest-listings-watch.json` | `workflows/make/hotpads-newest-listings-watch.blueprint.json` | Scheduled `sortBy: "newest"` poll sorted by ISO `listed_at` to alert on fresh HotPads rentals |
| Rental Lead Scorer | `workflows/n8n/hotpads-rental-lead-scorer.json` | `workflows/make/hotpads-rental-lead-scorer.blueprint.json` | Scheduled city or ZIP search filtering by minimum `lead_score` and ranking by score and `units_available` |
| Pet-Friendly & Detail Enricher | `workflows/n8n/hotpads-pet-friendly-detail-enricher.json` | `workflows/make/hotpads-pet-friendly-detail-enricher.blueprint.json` | Daily scan with `petsAllowed: "dogs,cats"` and `includeDetails: true` for `pet_policy`, `schools`, `available_date`, and city median rent benchmark |

## How to import into n8n (3 steps)

1. Subscribe to the free BASIC plan (10 requests per month, up to 200 listings) on [RapidAPI](https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper) and copy your `x-rapidapi-key`.
2. In n8n, set the `RAPIDAPI_KEY` environment variable (or replace `={{ $env.RAPIDAPI_KEY }}` in the HTTP Request node header with your RapidAPI credential).
3. Open a new workflow in n8n, select **Import from File**, and upload any JSON file from `workflows/n8n/`.

## How to import into Make.com (3 steps)

1. Open your Make.com dashboard and create a new Scenario.
2. Click the bottom toolbar menu (**...**), choose **Import Blueprint**, and upload any `.blueprint.json` file from `workflows/make/`.
3. Open module 1 (`HTTP - Make a request`) and replace `{{YOUR_RAPIDAPI_KEY}}` in the `x-rapidapi-key` header with your key from [RapidAPI](https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper).

## Copy-paste code quickstarts

### cURL (`examples/curl_quickstart.sh`)

```bash
curl --request POST \
  --url "https://hotpads-rental-scraper.p.rapidapi.com/" \
  --header "Content-Type: application/json" \
  --header "x-rapidapi-host: hotpads-rental-scraper.p.rapidapi.com" \
  --header "x-rapidapi-key: YOUR_RAPIDAPI_KEY" \
  --data '{"location":"austin-tx","propertyType":"apartments-for-rent","minPrice":1400,"maxPrice":3200,"minBeds":1,"sortBy":"newest","maxListings":5,"includePhotos":true}'
```

### Node.js (`examples/search_rentals.mjs`) and Python (`examples/search_rentals.py`)

```bash
RAPIDAPI_KEY=YOUR_RAPIDAPI_KEY node examples/search_rentals.mjs austin-tx apartments-for-rent 5
RAPIDAPI_KEY=YOUR_RAPIDAPI_KEY python3 examples/search_rentals.py austin-tx apartments-for-rent 5
```

## Live sample response (verified 2026-12-24)

Full 5-listing JSON response is committed in `examples/live-sample-response.json`. Sample listing for `austin-tx` apartments (`minPrice: 1400`, `maxPrice: 3200`, `minBeds: 1`, `sortBy: "newest"`):

```json
{
  "source": "hotpads.com",
  "listing_id": "25hhzvh",
  "name": "Presidium Waterford",
  "address": "9127 Research Blvd, Austin, TX 78758",
  "city": "Austin",
  "state": "TX",
  "zipcode": "78758",
  "price_min": 1469,
  "price_max": 2869,
  "beds_min": 0,
  "beds_max": 2,
  "baths_min": 1,
  "sqft_min": 546,
  "is_verified": true,
  "units_available": 12,
  "phone": "1-737-327-8116",
  "listed_at": "2026-12-23T22:18:43.206000+00:00",
  "lead_score": 60,
  "url": "https://hotpads.com/presidium-waterford-austin-tx-78758-25hhzvh/pad"
}
```

## RapidAPI pricing and quotas

Prices checked from [Hotpads Rental Scraper on RapidAPI](https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper/pricing):

| Plan | Monthly price | Requests / month | Max listings / month (at 20/request) |
|---|---|---|---|
| BASIC | $0.00 | 10 (hard cap) | 200 |
| PRO | $4.99 | 1,500 | 30,000 |
| ULTRA | $29.99 | 12,000 | 240,000 |
| MEGA | $99.99 | 45,449 | 908,980 |

## Run offline validation tests

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

The test suite validates every n8n workflow JSON, executes every n8n Code node in Node.js against `examples/live-sample-response.json`, validates every Make.com blueprint structure, and checks `schema.jsonld` and `llms.txt`.

## Frequently asked questions

### Do these workflows require a HotPads account or headless browser?
No. All authentication is handled via your `x-rapidapi-key` header on RapidAPI. This repository is independent and not affiliated with HotPads or Zillow.

### Can I connect Google Sheets, Airtable, or Slack to the output?
Yes. Every n8n Code node and Make.com `SetVariables` module outputs flat fields (`listing_id`, `name`, `address`, `zipcode`, `price_min`, `price_max`, `beds_min`, `beds_max`, `units_available`, `is_verified`, `phone`, `listed_at`, `lead_score`, `url`) ready to map into Google Sheets, Airtable, Notion, HubSpot, or Slack.

### Is there an MCP server for Claude, Cursor, or ChatGPT?
Yes. See the companion MIT-licensed MCP wrapper kit: [benthepythondev00/hotpads-rental-scraper-mcp](https://github.com/benthepythondev00/hotpads-rental-scraper-mcp).
