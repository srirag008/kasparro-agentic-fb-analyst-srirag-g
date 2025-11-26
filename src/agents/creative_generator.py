import os
from src.agents.data_agent import DataAgent
from src.utils.llm_client import LLMClient

class CreativeAgent:
    def __init__(self, data_agent: DataAgent):
        self.data_agent = data_agent
        self.llm = LLMClient()
        self.prompt_path = "prompts/creative_generator.md"

    def _load_prompt(self):
        """Loads the raw instruction text from the file."""
        if not os.path.exists(self.prompt_path):
            print(f"⚠️ Warning: Prompt file not found at {self.prompt_path}")
            return "You are an expert copywriter. {successful_examples} {insight_context}"
        with open(self.prompt_path, "r", encoding="utf-8") as f:
            return f.read()

    def generate_creatives(self, insight_str):
        print(f"🎨 Creative Agent: Dreaming up new ads for -> '{insight_str}'...")

        # Step 1: Get top performing ads
        code = """
top_ads = df[df['roas'] > 10][['creative_message', 'roas']].head(3)
print("--- SUCCESSFUL ADS ---")
print(top_ads.to_string(index=False))
"""
        successful_examples = self.data_agent.execute_code(code)
        
        # DEBUG: Let's see if we actually got data
        print(f"   (Debug) Context retrieved from DataAgent:\n{successful_examples[:100]}...") 

        # Step 2: Load the base instructions
        base_instructions = self._load_prompt()

        # Step 3: Construct a single powerful message
        # We combine everything into one message to ensure the AI sees it
        full_prompt = f"""
{base_instructions}

---
CONTEXT DATA:
The following are our best-performing ads (copy their style):
{successful_examples}

THE PROBLEM TO SOLVE:
{insight_str}

TASK:
Write 5 new Facebook ad headlines/descriptions now.
"""

        # Step 4: Call the Brain
        new_ads = self.llm.get_completion(full_prompt, system_message="You are a helpful creative assistant.")
        
        return new_ads

# TEST CODE
if __name__ == "__main__":
    # 1. Load Data
    data = DataAgent("data/synthetic_fb_ads_undergarments.csv")
    
    # 2. Init Creative Agent
    writer = CreativeAgent(data)
    
    # 3. Test it
    test_insight = "Our 'Video' ads are failing. We need punchy text for static images targeting young women."
    print("\n✨ Generated Ads:\n", writer.generate_creatives(test_insight))