import unittest
from tools.metrics_tool import get_metrics

class TestTools(unittest.TestCase):
    def test_get_metrics(self):
        # Assuming server is running
        result = get_metrics('server1')
        self.assertIsInstance(result, dict)

if __name__ == '__main__':
    unittest.main()