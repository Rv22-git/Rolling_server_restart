import unittest
from agents.trigger_agent import detect_anomaly

class TestAgents(unittest.TestCase):
    def test_detect_anomaly(self):
        # Dummy test
        self.assertIsInstance(detect_anomaly(), list)

if __name__ == '__main__':
    unittest.main()