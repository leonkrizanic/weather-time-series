import csv
from datetime import datetime, timezone
import os
import requests

# Spajamo adresu iz dijelova da se ne skrati pri kopiranju
url = "https://" + "https://open-meteo.com" + "/v1/forecast"

parametri = {
    "latitude": 45.4375,
    "longitude": 16.2900,
    "current": "temperature_2m,relative_humidity_2m,surface_pressure",
}

odgovor = requests.get(url, params=parametri, timeout=10).json()
trenutno = odgovor["current"]

vrijeme_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
temp = trenutno["temperature_2m"]
vlaga = trenutno["relative_humidity_2m"]
tlak = trenutno["surface_pressure"]

datoteka = "podaci.csv"
postoji = os.path.isfile(datoteka)

with open(datoteka, mode="a", newline="", encoding="utf-8") as f:
  pisac = csv.writer(f)
  if not postoji:
    pisac.writerow(["timestamp_utc", "temperatura", "vlaga", "tlak"])
  pisac.writerow([vrijeme_utc, temp, vlaga, tlak])
