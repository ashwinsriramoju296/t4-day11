"""Ingest the Kuwait infrastructure indicators CSV (World Bank via HDX)."""
import csv
import os

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "infrastructure_kwt_sample.csv")


def load_rows(path=None):
    path = path or DEFAULT_PATH
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = []
        for r in reader:
            rows.append({
                "country": r["Country Name"].strip(),
                "iso3": r["Country ISO3"].strip(),
                "year": int(r["Year"]),
                "indicator": r["Indicator Name"].strip(),
                "code": r["Indicator Code"].strip(),
                "value": float(r["Value"]) if r["Value"].strip() != "" else None,
            })
        return rows


def indicators_for(rows, code):
    return [r for r in rows if r["code"] == code]


def latest_value(rows, code):
    cand = [r for r in rows if r["code"] == code and r["value"] is not None]
    if not cand:
        return None
    cand.sort(key=lambda r: r["year"])
    return cand[-1]


SITE_INDICATORS = {
    "container_port_traffic_teu": "IS.SHP.GOOD.TU",
    "liner_shipping_connectivity": "IS.SHP.GCNW.XQ",
    "electric_power_consumption_kwh_pc": "EG.USE.ELEC.KH.PC",
    "fixed_broadband_per_100": "IT.NET.BBND.P2",
    "mobile_subscriptions_per_100": "IT.CEL.SETS.P2",
    "air_passengers": "IS.AIR.PSGR",
    "renewable_freshwater_pc": "ER.H2O.INTR.PC",
}


def site_readiness(rows):
    """Return a list of {year, score, components} for years present in data.

    Score is the count of site-critical indicators that have a non-null value
    for that year, out of the known site indicators. No invented weights.
    """
    years = sorted({r["year"] for r in rows})
    by_year = {y: {r["code"]: r["value"] for r in rows if r["year"] == y} for y in years}
    out = []
    for y in years:
        vals = by_year[y]
        present = [code for code in SITE_INDICATORS.values() if vals.get(code) is not None]
        out.append({
            "year": y,
            "score": len(present),
            "total": len(SITE_INDICATORS),
            "components": {k: vals.get(v) for k, v in SITE_INDICATORS.items()},
        })
    return out


if __name__ == "__main__":
    rows = load_rows()
    print("loaded", len(rows), "rows")
    rr = site_readiness(rows)
    for r in rr[-5:]:
        print(r["year"], r["score"], "/", r["total"])
