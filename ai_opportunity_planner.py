#!/usr/bin/env python3
"""Explainable AI opportunity and career planning from a local JSON profile."""
import argparse, json
from pathlib import Path

DOMAINS = {
    "cybersecurity": {"offers": ["security log review", "security checklist automation", "phishing-awareness training"], "skills": ["Python", "log analysis", "secure coding"]},
    "automation": {"offers": ["workflow automation for small teams", "document-processing assistants", "report-generation services"], "skills": ["Python", "APIs", "testing"]},
    "data": {"offers": ["small-business dashboard setup", "data-cleaning services", "privacy-aware reporting"], "skills": ["Python", "spreadsheets", "data visualization"]},
    "education": {"offers": ["beginner coding workshops", "practical AI study guides", "technical documentation services"], "skills": ["communication", "teaching", "technical writing"]},
}

def plan(profile):
    skills = {str(x).lower() for x in profile.get("skills", [])}
    interests = {str(x).lower() for x in profile.get("interests", [])}
    text = " ".join(sorted(skills | interests))
    matches = [(name, data) for name, data in DOMAINS.items() if name in text]
    if not matches:
        matches = list(DOMAINS.items())[:2]
    budget = profile.get("budget", "unknown")
    hours = profile.get("hours_per_week", "unknown")
    results = []
    for domain, data in matches[:3]:
        matched_skills = [s for s in data["skills"] if s.lower() in text]
        results.append({
            "domain": domain,
            "ideas": data["offers"],
            "why_it_fits": matched_skills or ["can be developed through a small prototype"],
            "next_30_days": ["interview three potential users", "build a small local prototype", "document results and limitations", "offer a low-risk pilot"],
            "skills_to_build": data["skills"],
            "risks": ["demand is unproven", "income is not guaranteed", "protect customer data and obtain permission"],
        })
    return {"profile_constraints": {"budget": budget, "hours_per_week": hours}, "recommendations": results, "disclaimer": "These are research and planning suggestions, not promises of profit or employment."}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("profile", type=Path)
    ap.add_argument("-o", "--output", type=Path)
    args = ap.parse_args()
    result = plan(json.loads(args.profile.read_text(encoding="utf-8")))
    text = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output: args.output.write_text(text, encoding="utf-8")
    else: print(text, end="")

if __name__ == "__main__": main()
