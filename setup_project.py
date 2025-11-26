import os

# Define the exact folder structure required by Kasparro
structure = {
    "config": ["config.yaml"],
    "data": ["README.md"], 
    "prompts": [
        "planner.md", 
        "data_agent.md", 
        "insight_agent.md", 
        "evaluator.md", 
        "creative_generator.md"
    ],
    "reports": ["report.md", "insights.json", "creatives.json"],
    "reports/observability": [],
    "logs": [],
    "src": ["__init__.py", "run.py"],
    "src/agents": [
        "__init__.py", 
        "planner.py", 
        "data_agent.py", 
        "insight_agent.py", 
        "evaluator.py", 
        "creative_generator.py"
    ],
    "src/utils": ["__init__.py", "logger.py", "llm_client.py"],
    "tests": ["__init__.py", "test_evaluator.py"],
}

# Define content for specific files
file_contents = {
    "config/config.yaml": """
project_name: "Kasparro Agentic Analyst"
llm:
  model: "gpt-4o"
  temperature: 0.0
random_seed: 42
paths:
  data: "data/synthetic_fb_ads_undergarments.csv"
  prompts: "prompts/"
  reports: "reports/"
""",
    ".gitignore": """
__pycache__/
.venv
.env
*.csv
reports/*.json
reports/*.md
!reports/.gitkeep
""",
    "requirements.txt": """
pandas==2.2.0
openai==1.12.0
python-dotenv==1.0.1
pyyaml==6.0.1
tabulate==0.9.0
pytest==8.0.0
colorama==0.4.6
""",
    "README.md": """
# Kasparro Agentic Analyst - Srirag G
Run: python src/run.py "Why did ROAS drop?"
"""
}

def create_structure():
    print("🚀 Initializing Project Structure...")
    for folder, files in structure.items():
        os.makedirs(folder, exist_ok=True)
        for file in files:
            path = os.path.join(folder, file)
            content = file_contents.get(path, "")
            if not os.path.exists(path):
                with open(path, "w", encoding="utf-8") as f:
                    f.write(content.strip())
    
    # Create root files
    for rf in [".gitignore", "requirements.txt", "README.md"]:
        if rf in file_contents:
            with open(rf, "w", encoding="utf-8") as f:
                f.write(file_contents[rf].strip())
    print("✅ Project Structure Created Successfully!")

if __name__ == "__main__":
    create_structure()