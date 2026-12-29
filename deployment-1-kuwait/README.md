# Deployment 1: Kuwait - Site Engineering Team (Archetype)

Client archetype: a building contractor's site engineering team. Country: Kuwait.
Primary industry: 22 Civil Architecture / Engineering.

## Scope
AI-assisted site readiness and infrastructure tracking for a Kuwaiti building contractor's site engineering team. The prototype reads the World Bank Kuwait infrastructure indicators and produces a per-year site readiness score across port, shipping, electricity, broadband, mobile, air, and water indicators.

## Client stack
- Python 3.12 standard library (no external dependencies)
- CSV data file (sample committed; full source linked)
- Optional: Neon Postgres for run logging (DATABASE_URL)
- Demo endpoint: HTTP GET /health and /summary on port 8011

## Data path
Source: World Bank "Kuwait - Infrastructure" (HDX). Downloaded CSV -> data/infrastructure_kwt_sample.csv -> ingest.load_rows -> site_readiness -> demo /summary and Neon deployment_runs.

## Week-by-week milestones
- Week 1: open and verify dataset page; commit sample; stand up ingest + tests.
- Week 2: implement readiness scoring; add demo endpoint.
- Week 3: add Neon sync; run from fresh clone; verify tests.
- Week 4: go-live check; handover run log.

## Go-live check
- `python -m unittest discover -s tests` returns OK.
- `python src/demo_server.py` serves /summary with real rows.
- Neon deployment_runs has a row for this deployment.

## Expansion and revenue plan
- Add contractor-specific site checklists and as-built drawing checks.
- Expand to multi-site portfolio dashboards.
- Offer monthly data refresh and alerting.

## Pricing (KWD)
- Monthly retainer: 1,200 KWD
- First 90-day fee: 3,600 KWD

## Thinking skills
1. First-principles decomposition
2. Systems thinking
3. Data-driven inference
4. Constraint-based prioritization
5. Domain immersion

## Key Insight
Site readiness for a contractor is a function of measurable infrastructure indicators, not gut feel.

## Decision Made
Use the World Bank infrastructure indicators as the single source of truth for site readiness.

## Risk Killed
Risk that the prototype depends on a vendor API that can disappear; mitigated by committing the sample CSV.

## Channel that wins the deal
Direct outreach to site engineering managers at Kuwaiti building contractors.

## Two fused industries with a real shared buyer
Civil Architecture / Engineering fused with Infrastructure / Construction; shared buyer is the site engineering manager at a building contractor.
