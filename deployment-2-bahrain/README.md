# Deployment 2: Bahrain - Restaurant Group Operations Team (Archetype)

Client archetype: a multi-site restaurant group operations team. Country: Bahrain.
Primary industry: 17 Restaurants.

## Scope
AI-assisted multi-site restaurant operations view for a Bahrain restaurant group. The prototype reads the Bahrain open data "Geographical Locations of Restaurants & Cafes" and produces counts by governorate and subtype, plus data-quality flags for missing coordinates.

## Client stack
- Python 3.12 standard library (no external dependencies)
- CSV data file (sample committed; full source linked)
- Optional: Neon Postgres for run logging (DATABASE_URL)
- Demo endpoint: HTTP GET /health and /summary on port 8012

## Data path
Source: Bahrain Open Data Portal. Downloaded CSV -> data/restaurants_cafes_sample.csv -> ingest.load_rows -> by_governorate / by_subtype -> demo /summary and Neon deployment_runs.

## Week-by-week milestones
- Week 1: open and verify dataset page; commit sample; stand up ingest + tests.
- Week 2: implement ops aggregations; add demo endpoint.
- Week 3: add Neon sync; run from fresh clone; verify tests.
- Week 4: go-live check; handover run log.

## Go-live check
- `python -m unittest discover -s tests` returns OK.
- `python src/demo_server.py` serves /summary with real rows.
- Neon deployment_runs has a row for this deployment.

## Expansion and revenue plan
- Add per-site sales and staffing signals.
- Add anomaly alerts for underperforming sites.
- Expand to delivery and reservation data.

## Pricing (BHD)
- Monthly retainer: 450 BHD
- First 90-day fee: 1,350 BHD

## Thinking skills
1. First-principles decomposition
2. Systems thinking
3. Data-driven inference
4. Constraint-based prioritization
5. Domain immersion

## Key Insight
Multi-site restaurant ops improves when location and subtype data is clean and grouped by governorate.

## Decision Made
Use the Bahrain open data restaurant locations as the baseline location layer.

## Risk Killed
Risk of stale location data; mitigated by re-running ingest on each refresh.

## Channel that wins the deal
Referral from a Bahrain restaurant association or food group.

## Two fused industries with a real shared buyer
Restaurants fused with Retail / Location Analytics; shared buyer is the operations manager of a multi-site restaurant group.
