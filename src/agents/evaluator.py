import os
from src.agents.data_agent import DataAgent
from src.utils.llm_client import LLMClient

class EvaluatorAgent:
    def __init__(self, data_agent: DataAgent):
        self.data_agent = data_agent
        self.llm = LLMClient()
        self.prompt_path = "prompts/evaluator.md"

    def _load_prompt(self):
        if not os.path.exists(self.prompt_path):
            return "Pass or Fail this claim based on evidence."
        with open(self.prompt_path, "r", encoding="utf-8") as f:
            return f.read()

    def validate(self, claim):
        print(f"⚖️ Evaluator: Fact-checking claim -> '{claim}'...")

        # Step 1: Ask LLM to write code to verify this specific claim
        # We use a mini-prompt here to get the Python code
        code_gen_prompt = f"""
        Write pandas code to verify this claim: "{claim}"
        The dataframe is named 'df'.
        Print the relevant numbers. Do not generate charts.
        Example: If claim is 'ROAS is up', print(df['roas'].mean())
        """
        code = self.llm.get_completion(code_gen_prompt, system_message="You are a python expert. Output ONLY code.")
        
        # Clean up code (remove markdown backticks if AI adds them)
        code = code.replace("```python", "").replace("```", "").strip()
        
        # Step 2: Run the code
        evidence = self.data_agent.execute_code(code)
        print(f"   (Evidence Found): {evidence.strip()[:100]}...")

        # Step 3: Grade the result
        base_prompt = self._load_prompt()
        final_prompt = base_prompt.replace("{claim}", claim).replace("{evidence}", evidence)
        
        verdict = self.llm.get_completion("Grade this now.", system_message=final_prompt)
        
        return verdict

# TEST CODE
if __name__ == "__main__":
    # 1. Load Data
    data = DataAgent("data/synthetic_fb_ads_undergarments.csv")
    judge = EvaluatorAgent(data)
    
    # 2. Test a TRUE claim
    print("\n--- Test 1: True Claim ---")
    print(judge.validate("Facebook has higher spend than Instagram."))
    
    # 3. Test a FALSE claim
    print("\n--- Test 2: False Claim ---")
    print(judge.validate("ROAS is consistently above 50."))