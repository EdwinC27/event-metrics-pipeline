"""
Step 5: Pipeline orchestration.
This file defines the PipelineApp class, which integrates all previous steps:
validates events, processes metrics, stores them in CSV, and runs the FastAPI server.
"""

import uvicorn
from validator import EventValidator
from event_processor import EventProcessor
from storage import MetricsStorage
from endpoint import MetricsAPI

EVENTS_FILE = "events.json"
CSV_FILE = "daily_metrics.csv"

class PipelineApp:
    def __init__(self, events_file=EVENTS_FILE, csv_file=CSV_FILE):
        self.validator = EventValidator()
        self.processor = EventProcessor(self.validator)
        self.storage = MetricsStorage()
        self.api = MetricsAPI(csv_file)
        self.events_file = events_file
        self.csv_file = csv_file

    def run(self):
        valid_events = self.processor.process(self.events_file)
        self.storage.save_metrics(valid_events, self.csv_file)
        uvicorn.run(self.api.app, host="0.0.0.0", port=8000)

app = PipelineApp().api.app

if __name__ == "__main__":
    PipelineApp().run()