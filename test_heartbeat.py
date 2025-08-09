import unittest
from main import process_heartbeats

class TestHeartbeatMonitoring(unittest.TestCase):
    def test_working_alert(self):
        events = [
            {"service": "test", "timestamp": "2025-01-01T00:00:00Z"},
            {"service": "test", "timestamp": "2025-01-01T00:04:00Z"}
        ]
        result = process_heartbeats(events, 60, 3)
        expected = [{"service": "test", "alert_at": "2025-01-01T00:04:00Z"}]
        self.assertEqual(result, expected)

    def test_near_miss(self):
        events = [
            {"service": "test", "timestamp": "2025-01-01T00:00:00Z"},
            {"service": "test", "timestamp": "2025-01-01T00:03:00Z"}
        ]
        result = process_heartbeats(events, 60, 3)
        expected = []
        self.assertEqual(result, expected)

    def test_unordered_input(self):
        events = [
            {"service": "test", "timestamp": "2025-01-01T00:04:00Z"},
            {"service": "test", "timestamp": "2025-01-01T00:00:00Z"}
        ]
        result = process_heartbeats(events, 60, 3)
        expected = [{"service": "test", "alert_at": "2025-01-01T00:04:00Z"}]
        self.assertEqual(result, expected)

    def test_malformed_events(self):
        events = [
            {"service": "test", "timestamp": "bad-timestamp"},
            {"service": "test"},  # Missing timestamp
            {"timestamp": "2025-01-01T00:00:00Z"},  # Missing service
            {"service": "test", "timestamp": "2025-01-01T00:00:00Z"},
            {"service": "test", "timestamp": "2025-01-01T00:04:00Z"}
        ]
        result = process_heartbeats(events, 60, 3)
        expected = [{"service": "test", "alert_at": "2025-01-01T00:04:00Z"}]
        self.assertEqual(result, expected)

if __name__ == '__main__':
    unittest.main()
