import unittest
from validator import EventValidator

class TestEventValidator(unittest.TestCase):
    def setUp(self):
        self.validator = EventValidator()

    def test_valid_search_event(self):
        event = {
            "user_id": "123",
            "timestamp": "2025-12-01T10:00:00Z",
            "event": "search",
            "properties": {"origin": "GDL", "destination": "MTY", "date": "2025/12/31"}
        }
        result = self.validator.validate(event)
        self.assertIsNotNone(result)

    def test_invalid_missing_user(self):
        event = {"timestamp": "2025-12-01T10:00:00Z", "event": "search", "properties": {}}
        result = self.validator.validate(event)
        self.assertIsNone(result)

    def test_invalid_timestamp(self):
        event = {"user_id": "123", "timestamp": "bad-date", "event": "search", "properties": {}}
        result = self.validator.validate(event)
        self.assertIsNone(result)