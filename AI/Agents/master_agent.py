"""
SpokenDreams Automation
Master AI Agent
Version: 1.1
"""

from AI.Research.research_engine import ResearchEngine


class MasterAgent:
    def __init__(self):
        print("===================================")
        print(" SpokenDreams Master AI Agent")
        print(" Version 1.1")
        print("===================================")

        self.research_engine = ResearchEngine()

    def start(self):
        print("Master AI Agent Started Successfully!\n")

        topics = self.research_engine.get_trending_topics()

        print("\nTrending Topics:\n")

        for index, topic in enumerate(topics, start=1):
            print(f"{index}. {topic}")


if __name__ == "__main__":
    agent = MasterAgent()
    agent.start()