#!/usr/bin/env node
const apiKey = process.env.RAPIDAPI_KEY;
if (!apiKey) {
  console.error("Set RAPIDAPI_KEY from https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper");
  process.exit(1);
}

const location = process.argv[2] || "austin-tx";
const propertyType = process.argv[3] || "apartments-for-rent";
const maxListings = Math.min(20, Math.max(1, Number(process.argv[4] || 5)));

const res = await fetch("https://hotpads-rental-scraper.p.rapidapi.com/", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "x-rapidapi-host": "hotpads-rental-scraper.p.rapidapi.com",
    "x-rapidapi-key": apiKey,
  },
  body: JSON.stringify({
    mode: "search",
    location,
    propertyType,
    sortBy: "newest",
    maxListings,
    includePhotos: true,
  }),
});

if (!res.ok) {
  console.error(`HTTP ${res.status}: ${await res.text()}`);
  process.exit(1);
}

const rows = await res.json();
console.log(JSON.stringify(rows, null, 2));
