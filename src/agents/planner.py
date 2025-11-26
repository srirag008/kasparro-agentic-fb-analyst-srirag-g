import os
import json
from src.utils.llm_client import LLMClient

class PlannerAgent:
    def __init__(self):
        self.llm = LLMClient()
        self.prompt_path = "prompts/planner.md"

    def _load_prompt(self):
        if not os.path.exists(self.prompt_path):
            return "Break this down into steps."
        with open(self.prompt_path, "r", encoding="utf-8") as f:
            return f.read()

    def create_plan(self, user_query):
        print(f"🧠 Planner: Thinking about '{user_query}'...")
        
        system_msg = self._load_prompt()
        
        # We force JSON format to make it easy to parse
        response = self.llm.get_completion(
            f"User Query: {user_query}\nOutput strictly valid JSON.", 
            system_message=system_msg
        )
        
        # Clean the response (sometimes AI adds ```json ... ```)
        cleaned_response = response.replace("```json", "").replace("```", "").strip()
        
        try:
            plan = json.loads(cleaned_response)
            return plan
        except json.JSONDecodeError:
            print("❌ Planner Error: Could not parse JSON plan.")
            return []

# TEST CODE
if __name__ == "__main__":
    planner = PlannerAgent()
    plan = planner.create_plan("My ads are failing. Find out why and fix it.")
    print("\n📋 The Plan:")
    for step in plan:
        print(f" - [{step['tool']}]: {step['instruction']}")