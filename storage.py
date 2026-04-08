"""
Step 3: Metrics generation and storage.
This file defines the MetricsStorage class, which takes valid events,
calculates daily metrics (searches, purchases, total purchased amount),
and saves them into a CSV file.
"""

import pandas as pd

class MetricsStorage:
    def save_metrics(self, valid_events, csv_file):
        df = pd.DataFrame(valid_events)
        df["date"] = pd.to_datetime(df["timestamp"]).dt.date

        metrics = (
            df.groupby(["date", "user_id"])
            .apply(lambda g: pd.Series({
                "searches": (g["event"] == "search").sum(),
                "purchases": (g["event"] == "purchase_complete").sum(),
                "total_purchased_amount": sum(
                    e.get("properties", {}).get("amount", 0)
                    for e in g.to_dict("records")
                    if e["event"] == "purchase_complete"
                )
            }))
            .reset_index()
        )

        metrics.to_csv(csv_file, index=False)
        print(f"Metrics saved to {csv_file}")