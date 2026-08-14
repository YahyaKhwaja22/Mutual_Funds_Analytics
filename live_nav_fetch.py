import requests
import pandas as pd
from pathlib import Path

schemes = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841",
}

output_dir = Path("data/raw")

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)
    response.raise_for_status()

    data = response.json()
    df = pd.DataFrame(data["data"])

    df.to_csv(output_dir / f"{name}_nav.csv", index=False)

    print(f"{name}: saved {len(df)} records")

print("All 5 schemes fetched successfully.")