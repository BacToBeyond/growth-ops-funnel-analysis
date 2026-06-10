"""
Growth Operations Funnel Analysis

Reads the synthetic funnel dataset, calculates conversion metrics,
and exports summary tables and charts.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "sample_funnel_data.csv"
CHARTS = ROOT

def load_data():
    df = pd.read_csv(DATA)
    for col in ["created_at","contacted_at","consultation_booked_at","consultation_completed_at","follow_up_sent_at","enrolled_at","payment_completed_at"]:
        df[col] = pd.to_datetime(df[col], errors="coerce")
    return df

def stage_summary(df):
    stages = {
        "Lead created": "created_at",
        "Contacted": "contacted_at",
        "Consultation booked": "consultation_booked_at",
        "Consultation completed": "consultation_completed_at",
        "Follow-up sent": "follow_up_sent_at",
        "Enrolled": "enrolled_at",
        "Payment completed": "payment_completed_at",
    }
    rows = []
    previous = None
    total = len(df)
    for stage, col in stages.items():
        count = df[col].notna().sum()
        rows.append({
            "stage": stage,
            "count": count,
            "conversion_from_previous": 1 if previous is None else count / previous,
            "conversion_from_lead": count / total,
        })
        previous = count
    return pd.DataFrame(rows)

def response_time_summary(df):
    df = df.copy()
    df["payment_completed"] = df["payment_completed_at"].notna()
    df["enrolled"] = df["enrolled_at"].notna()
    df["contacted"] = df["contacted_at"].notna()
    df["response_bucket"] = pd.cut(
        df["first_response_hours"],
        [0,6,12,24,48,96,10000],
        labels=["0-6h","6-12h","12-24h","24-48h","48-96h","96h+"],
        right=False
    )
    return df.groupby("response_bucket", observed=False).agg(
        leads=("lead_id","count"),
        contacted_rate=("contacted","mean"),
        enrolled_rate=("enrolled","mean"),
        paid_rate=("payment_completed","mean"),
        avg_lead_score=("lead_score","mean")
    ).reset_index()

def source_summary(df):
    df = df.copy()
    df["payment_completed"] = df["payment_completed_at"].notna()
    df["enrolled"] = df["enrolled_at"].notna()
    df["contacted"] = df["contacted_at"].notna()
    return df.groupby("lead_source").agg(
        leads=("lead_id","count"),
        avg_lead_score=("lead_score","mean"),
        avg_first_response_hours=("first_response_hours","mean"),
        contacted_rate=("contacted","mean"),
        enrolled_rate=("enrolled","mean"),
        paid_rate=("payment_completed","mean")
    ).sort_values("paid_rate", ascending=False).reset_index()

def make_charts(funnel, response, source):
    CHARTS.mkdir(exist_ok=True)

    plt.figure(figsize=(9,5))
    plt.bar(funnel["stage"], funnel["count"])
    plt.xticks(rotation=35, ha="right")
    plt.title("Funnel volume by stage")
    plt.ylabel("Number of leads")
    plt.tight_layout()
    plt.savefig(CHARTS / "funnel_by_stage.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8,5))
    plt.plot(response["response_bucket"].astype(str), response["paid_rate"] * 100, marker="o")
    plt.title("Payment conversion by first response time")
    plt.xlabel("First response time")
    plt.ylabel("Payment conversion rate (%)")
    plt.tight_layout()
    plt.savefig(CHARTS / "conversion_by_response_time.png", dpi=160)
    plt.close()

    plt.figure(figsize=(9,5))
    plt.bar(source["lead_source"], source["paid_rate"] * 100)
    plt.xticks(rotation=35, ha="right")
    plt.title("Payment conversion by lead source")
    plt.ylabel("Payment conversion rate (%)")
    plt.tight_layout()
    plt.savefig(CHARTS / "conversion_by_source.png", dpi=160)
    plt.close()

def main():
    df = load_data()
    funnel = stage_summary(df)
    response = response_time_summary(df)
    source = source_summary(df)

    funnel.to_csv(ROOT / "funnel_summary.csv", index=False)
    response.to_csv(ROOT / "response_time_summary.csv", index=False)
    source.to_csv(ROOT / "source_summary.csv", index=False)

    make_charts(funnel, response, source)

    print("Funnel summary")
    print(funnel.to_string(index=False))
    print("\nResponse time summary")
    print(response.to_string(index=False))
    print("\nSource summary")
    print(source.to_string(index=False))

if __name__ == "__main__":
    main()
