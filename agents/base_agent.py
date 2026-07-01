from abc import ABC, abstractmethod


class BaseAgent(ABC):
    """
    Base class for every RavenEye agent.
    """

    name = "BaseAgent"

    @abstractmethod
    def run(self, *args, **kwargs):
        """
        Execute the agent and return its result.
        """
        raise NotImplementedError