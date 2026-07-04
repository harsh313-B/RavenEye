import unittest

from orchestrator import Orchestrator


class TestOrchestrator(unittest.TestCase):

    def test_creation(self):
        orchestrator = Orchestrator()

        self.assertIsNotNone(orchestrator)

    def test_run(self):
        orchestrator = Orchestrator()

        report = orchestrator.run()

        self.assertIsNotNone(report)


if __name__ == "__main__":
    unittest.main()