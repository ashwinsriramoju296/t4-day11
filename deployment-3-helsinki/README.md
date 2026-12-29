# Deployment 3: Helsinki - Port or City Digital Twin Team (Archetype)

Client archetype: a port or city digital twin team. Country: Finland (Helsinki).
Primary industry: 44 Spatial Digital Twins.

## Scope
AI-assisted building stock analytics for a city digital twin team. The prototype reads the Helsinki 3D city model building data (Energy and Climate Atlas) and produces building counts by use and decade, total floor area, and data-quality flags for missing energy data.

## Client stack
- Python 3.12 standard library (no external dependencies)
- CSV data file (sample committed; full source linked)
- Optional: Neon Postgres for run logging (DATABASE_URL)
- Demo endpoint: HTTP GET /health and /summary on port 8013

## Data path
Source: Helsinki Region Infoshare "3D models of Helsinki". Downloaded XLSX -> converted sample CSV -> data/helsinki_buildings_sample.csv -> ingest.load_rows -> by_use / by_decade -> demo /summary and Neon deployment_runs.

## Week-by-week milestones
- Week 1: open and verify dataset page; extract sample; stand up ingest + tests.
- Week 2: implement building stock analytics; add demo endpoint.
- Week 3: add Neon sync; run from fresh clone; verify tests.
- Week 4: go-live check; handover run log.

## Go-live check
- `python -m unittest discover -s tests` returns OK.
- `python src/demo_server.py` serves /summary with real rows.
- Neon deployment_runs has a row for this deployment.

## Expansion and revenue plan
- Add energy demand forecasting per building.
- Add scenario simulation for refurbishment.
- Expand to district-level KPIs.

## Pricing (EUR)
- Monthly retainer: 3,500 EUR
- First 90-day fee: 10,500 EUR

## Thinking skills
1. First-principles decomposition
2. Systems thinking
3. Data-driven inference
4. Constraint-based prioritization
5. Domain immersion

## Key Insight
A city digital twin starts with a clean, queryable building stock table.

## Decision Made
Use the Helsinki Energy and Climate Atlas building table as the base layer.

## Risk Killed
Risk of unverifiable data; mitigated by committing a checksum-verified sample.

## Channel that wins the deal
Direct outreach to city digital twin and urban planning teams in EU cities.

## Two fused industries with a real shared buyer
Spatial Digital Twins fused with Energy / Climate Analytics; shared buyer is the city digital twin lead.
