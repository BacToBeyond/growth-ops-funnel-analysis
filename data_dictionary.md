# Data Dictionary

The dataset is synthetic and anonymised. It was created for a portfolio case study and does not contain real customer or company data.

| Column | Description |
|---|---|
| `lead_id` | Unique synthetic lead identifier. |
| `created_at` | Date and time the lead entered the funnel. |
| `country` | Country associated with the lead. |
| `lead_source` | Acquisition source such as referral, website, webinar, or paid search. |
| `customer_segment` | Broad customer segment. |
| `owner` | Team member responsible for the lead. Names are fictional. |
| `lead_score` | Synthetic score from 0 to 100 representing expected fit/quality. |
| `first_response_hours` | Hours between lead creation and first response. |
| `contacted_at` | Timestamp for first successful contact. Empty if not contacted. |
| `consultation_booked_at` | Timestamp when a consultation was booked. |
| `consultation_completed_at` | Timestamp when a consultation was completed. |
| `follow_up_sent_at` | Timestamp when follow-up was sent after consultation. |
| `enrolled_at` | Timestamp when the customer enrolled/converted. |
| `payment_completed_at` | Timestamp when payment was completed. |
| `primary_objection` | Main reason for drop-off or hesitation. |
| `final_stage` | Furthest stage reached by the lead. |
