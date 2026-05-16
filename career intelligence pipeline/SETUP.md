# Setup Guide — Career Intelligence Pipeline

This guide walks through the full setup of the pipeline from scratch.

---

## Prerequisites

- Apify account (free tier works)
- Make.com account (free tier works)
- Google account (for Google Sheets)
- Python 3.x with pandas and openpyxl
- Power BI Desktop (free)

---

## Step 1 — Apify: Configure the Scraper

1. Go to [apify.com](https://apify.com) and search for **LinkedIn Jobs Scraper** by bebity
2. Configure your search inputs:
   - Keywords (e.g. `Operations Analyst`, `Business Analyst`)
   - Location
   - Experience level
   - Job type
3. Run the scraper and verify JSON output
4. Go to **API → API Endpoints** and copy the **"Get last run dataset items"** URL:
   ```
   https://api.apify.com/v2/acts/bebity~linkedin-jobs-scraper/runs/last/dataset/items?token=YOUR_TOKEN
   ```

---

## Step 2 — Google Sheets: Create the Destination

1. Create a new Google Sheet named `Job Tracker`
2. Add these headers in row 1 (one per column, A through O):

```
Job Title | Company | Location | Job URL | Description | Status | Date Added | Contract Type | Work Type | Sector | Experience Level | Applicants | Apply Type | Poster Name | Poster URL
```

---

## Step 3 — Make.com: Build the Scenario

The scenario has three modules in this order:

```
HTTP (Make a request) → Iterator → Google Sheets (Add a row)
```

### Module 1 — HTTP

- **Type:** Make a request
- **Authentication:** No authentication
- **URL:** Apify endpoint URL with your token
- **Method:** GET
- **Parse response:** Yes

### Module 2 — Iterator

- **Array:** Select `Data[]` from the HTTP module output

This processes each job record individually.

### Module 3 — Google Sheets

- **Connection:** Sign in with Google
- **Spreadsheet:** Job Tracker
- **Sheet:** Sheet1
- **Use column headers as IDs:** Yes
- Map each column to the corresponding field from the Iterator:

| Column | Iterator field |
|--------|---------------|
| Job Title | `title` |
| Company | `companyName` |
| Location | `location` |
| Job URL | `jobUrl` |
| Description | `description` |
| Date Added | `publishedAt` |
| Contract Type | `contractType` |
| Work Type | `workType` |
| Sector | `sector` |
| Experience Level | `experienceLevel` |
| Applicants | `applicationsCount` |
| Apply Type | `applyType` |
| Poster Name | `posterFullName` |
| Poster URL | `posterProfileUrl` |

---

## Step 4 — Run the Pipeline

1. Click **Run once** in Make.com to test
2. Verify data appears in Google Sheets
3. Export to Excel for Power BI analysis

---

## Step 5 — Data Cleaning (Python)

Run the cleaning script to:
- Fix split columns
- Extract numeric applicant counts
- Standardise date format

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

## Step 6 — Power BI

1. Open Power BI Desktop
2. **Get Data → Excel** → select `JobTracker_clean.xlsx`
3. In Power Query: change `Date Added` type to **Date**, remove empty columns, click **Close & Apply**
4. Create DAX measures (see main README)
5. Build report with cards and bar charts

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| Make can't find Notion database | Share database with the integration manually via Connections |
| HTTP returns empty array | Check Apify token and run status |
| Iterator not splitting records | Verify Parse Response is ON in HTTP module |
| Date format errors in Power BI | Change column type to Date in Power Query |
| Description field too long | Use `substring(field; 0; 1999)` in Make |

---

## Notes

- The Notion integration has known issues with the Legacy module in Make.com. Google Sheets is the recommended destination for the MVP pipeline.
- Apify free tier has limited monthly runs — plan scraping frequency accordingly.
- Always add `status=SUCCEEDED` to the Apify API URL to avoid fetching failed runs:
  ```
  ...runs/last/dataset/items?token=YOUR_TOKEN&status=SUCCEEDED
  ```
