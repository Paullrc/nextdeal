
import json
from pathlib import Path
from datetime import datetime, timezone

# Fichier des prix
PRICE_FILE = Path("data/prices.json")

PRICE_FILE.parent.mkdir(parents=True, exist_ok=True)

# Charger les données existantes
if PRICE_FILE.exists():
    with open(PRICE_FILE, "r", encoding="utf-8") as file:
        prices = json.load(file)
else:
    prices = {
        "last_update": None,
        "products": []
    }

# Mise à jour de la date
prices["last_update"] = datetime.now(timezone.utc).isoformat()

# Enregistrer
with open(PRICE_FILE, "w", encoding="utf-8") as file:
    json.dump(prices, file, ensure_ascii=False, indent=2)

print("NEXTDEAL : fichier des prix actualisé.")
