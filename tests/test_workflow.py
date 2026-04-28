import unittest
from workflows.rolling_restart import rolling_restart

class TestWorkflow(unittest.TestCase):
    def test_rolling_restart(self):
        result = rolling_restart()
        self.assertIsInstance(result, bool)

if __name__ == '__main__':
    unittest.main()