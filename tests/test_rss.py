import unittest

from agents.rss_agent import RSSAgent


class TestRSSAgent(unittest.TestCase):

    def test_run_returns_list(self):
        agent = RSSAgent()
        result = agent.run()

        self.assertIsInstance(result, list)

    def test_agent_name(self):
        agent = RSSAgent()

        self.assertEqual(agent.name, "RSSAgent")


if __name__ == "__main__":
    unittest.main()