import unittest

from agents.github_agent import GitHubAgent


class TestGitHubAgent(unittest.TestCase):

    def test_run_returns_list(self):
        agent = GitHubAgent()
        result = agent.run()

        self.assertIsInstance(result, list)

    def test_agent_name(self):
        agent = GitHubAgent()

        self.assertEqual(agent.name, "GitHubAgent")


if __name__ == "__main__":
    unittest.main()