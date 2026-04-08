import unittest
from validator import EventValidator
from event_processor import EventProcessor

class TestEventProcessor(unittest.TestCase):
    def setUp(self):
        self.processor = EventProcessor(EventValidator())

    def test_process_valid_events(self):
        events = [
            {"user_id": "1", "timestamp": "2025-12-01T10:00:00Z", "event": "search",
             "properties": {"origin": "gdl", "destination": "mty", "date": "2025/12/31"}}
        ]
        # simulate reading from file
        valid_events = [self.processor.validator.validate(e) for e in events]
        self.assertEqual(len(valid_events), 1)