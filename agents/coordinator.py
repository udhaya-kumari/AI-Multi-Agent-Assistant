from researcher import ResearcherAgent


class CoordinatorAgent:

    def __init__(self):

        self.name = "Coordinator"

        self.researcher = ResearcherAgent()

    def process(self, task):

        print("\n===== COORDINATOR =====")
        print("Received task:")
        print(task)

        print("\nDelegating task to Researcher...")

        result = self.researcher.process(task)

        print("\nResearcher completed the task.")

        return result


if __name__ == "__main__":

    coordinator = CoordinatorAgent()

    task = "Research the impact of AI on education."

    result = coordinator.process(task)

    print("\n===== FINAL RESULT =====")
    print(result)