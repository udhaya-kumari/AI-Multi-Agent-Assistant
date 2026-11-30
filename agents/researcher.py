class ResearcherAgent:

    def __init__(self):
        self.name = "Researcher"

    def process(self, task):
        return f"Researcher received the task: {task}"


if __name__ == "__main__":

    agent = ResearcherAgent()

    result = agent.process(
        "Research AI applications in healthcare"
    )

    print(result)