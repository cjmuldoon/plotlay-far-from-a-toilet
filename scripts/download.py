"""Download the National Public Toilet Map (data.gov.au, CC BY 3.0 AU under the map's terms of use) into raw/.
The map is updated often; the numbers in this repo are from the export of 1 December 2026, which this script fetches.
For the latest export, take the CSV link from https://data.gov.au/data/dataset/national-public-toilet-map
  python3 scripts/download.py"""
import os, urllib.request
URL = "https://data.gov.au/data/dataset/553b3049-2b8b-46a2-95e6-640d7986a8c1/resource/34076296-6692-4e30-b627-67b7c4eb1027/download/toiletmapexport_261201_074429.csv"
os.makedirs("raw", exist_ok=True)
urllib.request.urlretrieve(URL, "raw/toiletmap.csv")
print("raw/toiletmap.csv", os.path.getsize("raw/toiletmap.csv"), "bytes")
