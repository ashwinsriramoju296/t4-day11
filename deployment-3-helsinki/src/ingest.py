"""Ingest the Helsinki 3D city model building sample (HRI)."""
import csv
import os

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "helsinki_buildings_sample.csv")


def load_rows(path=None):
    path = path or DEFAULT_PATH
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = []
        for r in reader:
            def num(key):
                v = (r.get(key) or "").strip()
                if v == "":
                    return None
                try:
                    return float(v)
                except ValueError:
                    return None
            def yr(key):
                v = (r.get(key) or "").strip()
                if v == "":
                    return None
                try:
                    return int(float(v))
                except ValueError:
                    return None
            rows.append({
                "id": (r.get("VTJ_PRT") or "").strip(),
                "address": (r.get("katuosoite") or "").strip(),
                "use": (r.get("kayttotarkoitus") or "").strip(),
                "group": (r.get("rakennusryhma") or "").strip(),
                "year_built": yr("valmistumisvuosi"),
                "floor_area_m2": num("Kokonaisala"),
                "floors": num("Kerroksia"),
                "heating": (r.get("lammitystapa") or "").strip(),
                "energy_source": (r.get("energialahde") or "").strip(),
                "electricity_kwh_2015": num("sahkoenergia_2015_kwh"),
                "district_heat_mwh_2015": num("kaukolampo_2015_mwh"),
                "cold_water_m3_2015": num("kylma_vesi_2015_m3"),
            })
        return rows


def by_use(rows):
    out = {}
    for r in rows:
        key = r["use"] or "unknown"
        out.setdefault(key, 0)
        out[key] += 1
    return out


def by_decade(rows):
    out = {}
    for r in rows:
        y = r["year_built"]
        if y is None:
            continue
        decade = (y // 10) * 10
        out.setdefault(decade, 0)
        out[decade] += 1
    return out


def missing_energy(rows):
    return [r for r in rows if r["electricity_kwh_2015"] is None and r["district_heat_mwh_2015"] is None]


def total_floor_area(rows):
    return sum(r["floor_area_m2"] for r in rows if r["floor_area_m2"] is not None)


if __name__ == "__main__":
    rows = load_rows()
    print("loaded", len(rows))
    print(by_use(rows))
    print(by_decade(rows))
    print("total floor area m2", total_floor_area(rows))
