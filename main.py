"""
SpokenDreams Automation
Main Entry Point
"""

from AI.Agents.master_agent import MasterAgent


def main():
    print("===================================")
    print(" Starting SpokenDreams Automation")
    print("===================================")

    agent = MasterAgent()
    agent.start()

    print("===================================")
    print(" System Ready")
    print("===================================")


if __name__ == "__main__":
    main()