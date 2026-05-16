# Career Intelligence Pipeline

A personal career intelligence system built to support a professional transition into Operations, Business Analysis, and Business Systems roles in Europe.

This project automates job data collection from LinkedIn, structures it for analysis, and extracts actionable market insights replacing manual job searching with a data-driven approach.

---

## Problem

Job searching is inefficient by default. Most professionals apply manually, without data on where opportunities concentrate, which roles dominate the market, or who to contact directly.

This system solves that by automating data collection and turning raw job postings into structured intelligence.

---

## Pipeline Architecture

```
LinkedIn Jobs
     ↓
Apify LinkedIn Jobs Scraper
     ↓
JSON output (50+ fields per job)
     ↓
Make.com (HTTP → Iterator → Google Sheets)
     ↓
Python (pandas) — data cleaning
     ↓
Power BI — dashboard and DAX analysis
```

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Apify | LinkedIn job scraping |
| Make.com | Workflow automation |
| Google Sheets | Pipeline validation destination |
| Python (pandas) | Data cleaning and transformation |
| Power BI | Dashboard and DAX measures |

---

## Data Structure

Each job record captures 15 fields:

| Field | JSON Source | Type |
|-------|------------|------|
| Job Title | `title` | Text |
| Company | `companyName` | Text |
| Location | `location` | Text |
| Job URL | `jobUrl` | URL |
| Description | `description` | Text |
| Date Added | `publishedAt` | Date |
| Contract Type | `contractType` | Text |
| Work Type | `workType` | Text |
| Sector | `sector` | Text |
| Experience Level | `experienceLevel` | Text |
| Applicants | `applicationsCount` | Text |
| Applicants Count | extracted from above | Number |
| Apply Type | `applyType` | Text |
| Poster Name | `posterFullName` | Text |
| Poster URL | `posterProfileUrl` | URL |

---

## Key Insights — Sample Run (50 Jobs, Europe, May 2026)

- **Business Analyst** is the dominant job title — 18% of all postings
- **Paris and London** concentrate 34% of all opportunities
- **60% of postings** include a named recruiter — enabling direct outreach
- **86% Easy Apply** — low friction to apply
- **94% Full-time** contracts
- **12 postings** still in the "first 25 applicants" window — low competition

---

## Dashboard Preview

![Career Intelligence Dashboard — Page 1](dashboard_page1.png)
![Career Intelligence Dashboard — Page 2](dashboard_page2.png)

---

## Power BI DAX Measures

```dax
Total Jobs = COUNTROWS(JOBTracker)

Jobs With Recruiter =
    COUNTROWS(FILTER(JOBTracker, JOBTracker[Poster Name] <> BLANK()))

% Jobs With Recruiter =
    DIVIDE([Jobs With Recruiter], [Total Jobs], 0)

Easy Apply Jobs =
    COUNTROWS(FILTER(JOBTracker, JOBTracker[Apply Type] = "EASY_APPLY"))

Full Time Jobs =
    COUNTROWS(FILTER(JOBTracker, JOBTracker[Contract Type] = "Full-time"))

Low Competition Jobs =
    COUNTROWS(FILTER(JOBTracker, JOBTracker[Applicants Count] <= 25))

High Competition Jobs =
    COUNTROWS(FILTER(JOBTracker, JOBTracker[Applicants Count] >= 200))

Average Applicants = AVERAGE(JOBTracker[Applicants Count])

Median Applicants = MEDIAN(JOBTracker[Applicants Count])
```

---

## Python Data Cleaning

The raw data from Apify requires cleaning before analysis:

- **Location standardisation** — 36 raw location values consolidated into clean city names
- **Applicants Count** — extracted numeric value from text ("146 applicants" → 146, "Over 200" → 200, "Be among the first 25" → 25)
- **Contract Type** — fixed split column issue from CSV export
- **Date Added** — converted to proper date format

```python
import pandas as pd
import re

df = pd.read_excel('JobTracker.xlsx')

# Fix Applicants Count
def clean_applicants(val):
    if pd.isna(val): return None
    val = str(val)
    if 'first 25' in val.lower(): return 25
    if 'over 200' in val.lower(): return 200
    match = re.search(r'\d+', val)
    return int(match.group()) if match else None

df['Applicants Count'] = df['Applicants'].apply(clean_applicants)
df['Date Added'] = pd.to_datetime(df['Date Added'], errors='coerce')
df.to_excel('JobTracker_clean.xlsx', index=False)
```

---

## Project Philosophy

This is not a mass application tool.

The goal is to build a semi-automated system that enables:
- Smarter, targeted outreach based on real data
- Market pattern recognition
- Strategic professional positioning
- Practical proof of operations and systems thinking skills

---

## Roadmap

- [x] Apify scraper configured and validated
- [x] Make.com pipeline: HTTP → Iterator → Google Sheets
- [x] Python data cleaning and location standardisation
- [x] Power BI dashboard with DAX measures
- [ ] Notion integration
- [ ] Automated job scoring with AI
- [ ] Recruiter outreach tracker
- [ ] Keyword frequency analysis from job descriptions
- [ ] Scheduled pipeline runs

---

## Author

**Benilde Maela**
[github.com/Bmaela](https://github.com/Bmaela)

Operations | Business Systems | Process Improvement | BI
