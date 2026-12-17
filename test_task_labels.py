import unittest
from task_labels import get_task_status, get_priority_label


class TestTaskLabels(unittest.TestCase):

    def test_task_status(self):
        self.assertEqual(get_task_status(True), "Completed")
        self.assertEqual(get_task_status(False), "Pending")

    def test_high_priority(self):
        self.assertEqual(get_priority_label(1), "High")

    def test_medium_priority(self):
        self.assertEqual(get_priority_label(2), "Medium")

    def test_low_priority(self):
        self.assertEqual(get_priority_label(3), "Low")

    def test_invalid_priority(self):
        self.assertEqual(get_priority_label(99), "Unknown")

    def test_invalid_type(self):
        self.assertEqual(get_priority_label("1"), "Unknown")


if __name__ == "__main__":
    unittest.main()
