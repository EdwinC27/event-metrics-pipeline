"""
Step 2: Event processing.
This file defines the EventProcessor class, which uses the validator
to filter events and return only those that are valid and ready for metrics.
"""

import json
from validator import EventValidator

class EventProcessor:
    def __init__(self, validator: EventValidator):
        self.validator = validator

    def process(self, events_file):
        with open(events_file, "r") as f:
            events = json.load(f)

        valid_events = [self.validator.validate(e) for e in events]
        return [e for e in valid_events if e]