#!/usr/bin/env bash
set -euo pipefail

: "${RAPIDAPI_KEY:?Set RAPIDAPI_KEY from https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper}"

curl --silent --show-error --request POST \
  --url "https://hotpads-rental-scraper.p.rapidapi.com/" \
  --header "Content-Type: application/json" \
  --header "x-rapidapi-host: hotpads-rental-scraper.p.rapidapi.com" \
  --header "x-rapidapi-key: ${RAPIDAPI_KEY}" \
  --data '{"location":"austin-tx","propertyType":"apartments-for-rent","minPrice":1400,"maxPrice":3200,"minBeds":1,"sortBy":"newest","maxListings":5,"includePhotos":true}'
