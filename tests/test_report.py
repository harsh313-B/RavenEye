import os
import unittest

from tools.report_service import generate_report


class TestReportGeneration(unittest.TestCase):

    def test_generate_report(self):
        sample = [
            "# Sample Report\n\n",
            "This is a test.\n"
        ]

        filename = generate_report(sample)

        self.assertTrue(os.path.exists(filename))

        os.remove(filename)


if __name__ == "__main__":
    unittest.main()