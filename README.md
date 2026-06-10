# Growth Operations Funnel Analysis

A compact operations analytics case study built to show how I approach a funnel problem: understand the customer journey, identify where momentum is lost, and turn the analysis into practical operating recommendations.

The dataset is synthetic and anonymised. It is not real customer or company data.

## Why I built this

In strategy and operations work, the problem is rarely just “more leads” or “more activity.” The harder question is usually: where is the system leaking, why is it happening, and what can be changed without making the process more complicated for the team?

This project analyses a customer/enrollment-style funnel across:

- stage-by-stage conversion
- first response time
- lead source quality
- common objections
- operational recommendations

## Tools used

- Python
- pandas
- matplotlib
- SQL

## Files in this repository

| File | Purpose |
|---|---|
| `sample_funnel_data.csv` | Synthetic/anonymised funnel dataset |
| `analyze_funnel.py` | Python analysis script |
| `funnel_analysis.ipynb` | Jupyter notebook version of the analysis |
| `funnel_queries.sql` | SQL queries for funnel analysis |
| `funnel_summary.csv` | Funnel stage summary |
| `response_time_summary.csv` | Conversion by first response time |
| `source_summary.csv` | Conversion by lead source |
| `objection_summary.csv` | Objection analysis |
| `recommendations.md` | Business recommendations |
| `data_dictionary.md` | Explanation of dataset columns |
| `application_blurb.md` | Short portfolio description for applications |

## Charts

### Funnel volume by stage

![Funnel volume by stage](funnel_by_stage.png)

### Payment conversion by first response time

![Payment conversion by first response time](conversion_by_response_time.png)

### Payment conversion by lead source

![Payment conversion by lead source](conversion_by_source.png)

## Key findings

### 1. The largest volume drop happens before completed consultations

The funnel starts with 520 leads. The main issue is not only final conversion; it is the loss of leads before they reach a proper consultation. This points to response discipline, booking quality, and no-show reduction as priority areas.

### 2. Faster first response is linked to stronger conversion

Leads contacted within the first 12 hours perform better than slower-response leads. This is a practical operating lever: clearer ownership, response targets, and follow-up tracking.

### 3. Referral and webinar leads are higher quality than broad acquisition sources

Referral and webinar leads show stronger downstream conversion than Instagram or paid search. This does not mean lower-performing channels should be removed immediately. It means the team should separate volume channels from quality channels and adjust follow-up by source.

### 4. Objections are operational signals

Price, timing, and “need more information” objections should feed back into the operating system: better pre-call education, clearer pricing explanation, stronger reminders, and more structured post-call follow-up.

## Recommendations

1. Create a same-day response target for qualified leads.
2. Segment follow-up by source instead of treating all leads the same.
3. Add a pre-consultation confirmation step to reduce no-shows.
4. Track objections consistently and review them weekly.
5. Build a simple operating dashboard around response time, consultation completion, enrollment, and payment conversion.

## How to run

```bash
pip install -r requirements.txt
python analyze_funnel.py
```

The project already includes the generated summary tables and charts, so it can also be reviewed without running the code.
