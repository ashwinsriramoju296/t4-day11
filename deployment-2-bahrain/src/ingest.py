"""Ingest the Bahrain 'Geographical Locations of Restaurants & Cafes' dataset."""
import csv
import os

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "restaurants_cafes_sample.csv")


def load_rows(path=None):
    path = path or DEFAULT_PATH
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f, delimiter=";")
        rows = []
        for r in reader:
            try:
                lon = float(r["x_longitude"]) if r["x_longitude"].strip() != "" else None
            except ValueError:
                lon = None
            try:
                lat = float(r["y_latitude"]) if r["y_latitude"].strip() != "" else None
            except ValueError:
                lat = None
            rows.append({
                "id": r["n"].strip(),
                "name": r["name"].strip(),
                "name_ar": r["l_sm"].strip(),
                "type": r["type"].strip(),
                "subtype": r["subtype"].strip(),
                "block": r["block"].strip(),
                "governorate": r["governorate"].strip(),
                "longitude": lon,
                "latitude": lat,
            })
        return rows


def by_governorate(rows):
    out = {}
    for r in rows:
        out.setdefault(r["governorate"], 0)
        out[r["governorate"]] += 1
    return out


def by_subtype(rows):
    out = {}
    for r in rows:
        out.setdefault(r["subtype"], 0)
        out[r["subtype"]] += 1
    return out


def missing_coords(rows):
    return [r for r in rows if r["longitude"] is None or r["latitude"] is None]


def top_governorates(rows, n=4):
    d = by_governorate(rows)
    return sorted(d.items(), key=lambda kv: kv[1], reverse=True)[:n]


if __name__ == "__main__":
    rows = load_rows()
    print("loaded", len(rows))
    print(by_governorate(rows))
    print(by_subtype(rows))
