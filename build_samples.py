"""Run beside events.csv, CA.zip and PNW.zip with numpy and netCDF4 installed."""
from pathlib import Path
from datetime import date, timedelta
import csv
import zipfile
import numpy as np
from netCDF4 import Dataset

ROOT = Path(__file__).resolve().parent
FIELDS = ("fire", "prcp", "u10", "v10", "sm", "ndvi", "dem")

def load_day(archive, path):
    with Dataset("day", memory=archive.read(path)) as ds:
        return np.stack([ds[key][:].astype("f4").filled(np.nan) for key in FIELDS])

def build():
    output = ROOT / "samples"
    output.mkdir(exist_ok=True)
    with (ROOT / "events.csv").open(encoding="utf-8-sig") as source:
        events = list(csv.DictReader(source))
    for region in ("PNW", "CA"):
        with zipfile.ZipFile(ROOT / (region + ".zip")) as archive:
            for row in events:
                days = int(row["days"])
                if days <= 12 or (row["state"] == "CA") != (region == "CA"):
                    continue
                year, event = row["year"], row["event"]
                split = "test_ca" if region == "CA" else (
                    "train" if int(year) <= 2020 else "val" if year == "2021" else "test_pnw")
                folder = output / split / year / event
                folder.mkdir(parents=True, exist_ok=True)
                start = date.fromisoformat(row["start"])
                history = []
                for i in range(days):
                    day = start + timedelta(days=i)
                    path = f"{year}/{event}/{year}_{event}_daily.shp_100_{day}.tif.nc"
                    current = load_day(archive, path)
                    fire = current[0]
                    if not np.isin(fire, [0, 1]).all():
                        raise ValueError(path)
                    if i >= 10:
                        previous = history[-1][0].astype(bool)
                        target = (fire == 1) & ~previous
                        yield split, event, day, int(target.sum())
                        np.savez(folder / f"{day}.npz", inputs=np.stack(history),
                                 target=target, valid_mask=~previous, fields=FIELDS)
                        history.pop(0)
                    history.append(current)

if __name__ == "__main__":
    with (ROOT / "samples.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["split", "event", "target_date", "growth_pixels"])
        writer.writerows(build())

