import os
from src.agents.data_agent import DataAgent
from src.utils.llm_client import LLMClient

class InsightAgent:
    def __init__(self, data_agent: DataAgent):
        self.data_agent = data_agent
        self.llm = LLMClient()
        self.prompt_path = "prompts/insight_agent.md"

    def _load_prompt(self):
        """Reads the prompt template from the file."""
        if not os.path.exists(self.prompt_path):
            return "You are a helpful analyst."
        with open(self.prompt_path, "r", encoding="utf-8") as f:
            return f.read()

    def analyze(self, user_query):
        """
        1. Asks the Data Agent to get the numbers.
        2. Sends those numbers to the LLM to get an explanation.
        """
        print(f"🕵️ Insight Agent: Analyzing '{user_query}'...")

        # Step 1: We need data. For now, let's get a summary of the whole dataset.
        # (In the advanced version, the LLM will decide exactly what data to fetch)
        data_summary = self.data_agent.execute_code("print(df.describe())") 
        
        # Step 2: Prepare the prompt for the LLM
        base_prompt = self._load_prompt()
        final_prompt = base_prompt.replace("{data_context}", str(data_summary))
        
        # Step 3: Ask the LLM
        messages = f"User Question: {user_query}\n\nData Evidence:\n{data_summary}"
        insight = self.llm.get_completion(messages, system_message=final_prompt)
        
        return insight

# TEST CODE (Runs if you execute this file directly)
if __name__ == "__main__":
    # 1. Initialize Data Agent
    data_path = "data/synthetic_fb_ads_undergarments.csv"
    data_agent = DataAgent(data_path)
    
    # 2. Initialize Insight Agent
    analyst = InsightAgent(data_agent)
    
    # 3. Ask a question
    question = "Give me a high-level summary of our ad performance."
    print("\n💬 Final Answer:\n", analyst.analyze(question))