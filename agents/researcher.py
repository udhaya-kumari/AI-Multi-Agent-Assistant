from llm_agent import LLMAgent


class ResearcherAgent:

    def __init__(self):
        self.name = "Researcher"
        self.llm = LLMAgent()

    def process(self, task):

        prompt = f"""
You are a Researcher Agent.

Your job is to research and explain a topic
clearly and accurately.

User task:
{task}

Provide:
1. Important facts
2. Key points
3. Relevant examples
4. A short conclusion

Keep the answer organized and easy to understand.
"""

        return self.llm.ask(prompt)


if __name__ == "__main__":

    researcher = ResearcherAgent()

    result = researcher.process(
        "Research the applications of AI in healthcare."
    )

    print("\n===== RESEARCHER RESULT =====")
    print(result)