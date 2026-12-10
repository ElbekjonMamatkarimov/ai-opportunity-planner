# AI Opportunity Planner

An explainable, local Python tool that turns a skills-and-interests profile into realistic AI business and career experiments.

## What it does

- Suggests small service and product ideas based on interests.
- Lists skills to build and a 30-day validation plan.
- Includes customer discovery, privacy, and demand risks.
- Produces JSON that can be reviewed or passed to another workflow.

It does not promise profit, predict employment, scrape markets, or make financial decisions. The recommendations are transparent rules, so users can inspect why an idea was suggested.

## Run

```bash
python3 ai_opportunity_planner.py sample_profile.json
python3 ai_opportunity_planner.py sample_profile.json --output plan.json
```

Standard library only. MIT licensed.
