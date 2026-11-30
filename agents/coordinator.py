class CoordinatorAgent:

    def __init__(self):
        self.name = "Coordinator"

    def delegate(self, task):
        print("Coordinator received:")
        print(task)

        print("\nDelegating task to Researcher...")

        researcher_task = f"Research this topic: {task}"

        return researcher_task


if __name__ == "__main__":

    coordinator = CoordinatorAgent()

    task = "Research AI applications in healthcare"

    result = coordinator.delegate(task)

    print("\nResearcher Task:")
    print(result)