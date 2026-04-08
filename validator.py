"""
Step 1: Event validation and transformation.
This file defines the EventValidator class, which checks each event,
rejects invalid ones, and normalizes the data so it is ready for processing.
"""

from datetime import datetime

class EventValidator:
    def validate(self, event):
        if not event.get("user_id"):
            return None
        try:
            datetime.fromisoformat(event["timestamp"].replace("Z", "+00:00"))
        except Exception:
            return None

        event["event"] = event["event"].lower()
        if event["event"] not in ["search", "purchase_complete"]:
            return None

        props = event.get("properties", {})

        if event["event"] == "purchase_complete":
            if not all(k in props for k in ["amount", "phone", "payment_method"]):
                return None
            if not str(props["phone"]).startswith("+") or len(props["phone"]) < 10:
                return None
            props["payment_method"] = props["payment_method"].lower()

        elif event["event"] == "search":
            if not all(k in props for k in ["origin", "destination", "date"]):
                return None
            props["origin"] = props["origin"].lower()
            props["destination"] = props["destination"].lower()

        event.setdefault("properties", {})
        return event