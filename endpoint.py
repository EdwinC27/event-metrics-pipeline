"""
Step 4: REST API.
This file defines the MetricsAPI class, which exposes a FastAPI endpoint
to query daily metrics from the CSV file.
"""

import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

class MetricsAPI:
    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.app = FastAPI()

        class StatsResponse(BaseModel):
            date: str
            total_users: int
            total_searches: int
            total_purchases: int
            total_purchased_amount: float

        @self.app.get("/daily_stats", response_model=StatsResponse)
        def daily_stats(date: str):
            df = pd.read_csv(self.csv_file)
            df["date"] = pd.to_datetime(df["date"]).dt.date
            filtered = df[df["date"] == pd.to_datetime(date).date()]

            if filtered.empty:
                return {
                    "date": date,
                    "total_users": 0,
                    "total_searches": 0,
                    "total_purchases": 0,
                    "total_purchased_amount": 0
                }

            return {
                "date": date,
                "total_users": filtered["user_id"].nunique(),
                "total_searches": filtered["searches"].sum(),
                "total_purchases": filtered["purchases"].sum(),
                "total_purchased_amount": filtered["total_purchased_amount"].sum()
            }