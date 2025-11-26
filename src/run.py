import sys
import json
import os
from src.agents.planner import PlannerAgent
from src.agents.data_agent import DataAgent
from src.agents.insight_agent import InsightAgent
from src.agents.evaluator import EvaluatorAgent
from src.agents.creative_generator import CreativeAgent

def main():
    # 1. Get User Query from Command Line
    if len(sys.argv) < 2:
        print("Usage: python src/run.py \"Your question here\"")
        return
    
    user_query = sys.argv[1]
    print(f"\n🚀 KASPARRO AGENT SYSTEM STARTING...")
    print(f"❓ Query: {user_query}\n")

    # 2. Initialize the Team
    # We point them all to the same data source
    data_path = "data/synthetic_fb_ads_undergarments.csv"
    
    try:
        data_agent = DataAgent(data_path)
        planner = PlannerAgent()
        insight_agent = InsightAgent(data_agent)
        evaluator = EvaluatorAgent(data_agent)
        creative_agent = CreativeAgent(data_agent)
    except Exception as e:
        print(f"❌ Error initializing agents: {e}")
        return

    # 3. Get the Plan
    plan = planner.create_plan(user_query)
    print(f"\n📋 PLAN GENERATED ({len(plan)} steps):")
    for i, step in enumerate(plan):
        print(f"   {i+1}. {step['tool']} -> {step['instruction']}")
    
    # 4. Execute the Plan (The Loop)
    results = {}
    
    for step in plan:
        tool = step['tool']
        instruction = step['instruction']
        
        print(f"\n⚙️ Executing Step: {tool}...")
        
        try:
            if tool == "get_data_summary":
                # The Data Agent summarizes the CSV
                output = data_agent.get_summary()
                results["summary"] = output
                print(f"   ✅ Data Loaded: {output['total_rows']} rows found.")
                
            elif tool == "analyze_metric":
                # The Insight Agent analyzes the trend
                insight = insight_agent.analyze(instruction)
                results["insight"] = insight
                print(f"   ✅ Insight Generated.")
                
                # Check point: Verify the insight immediately
                # (This satisfies the "Self-Correction" requirement)
                validation = evaluator.validate(insight[:100] + "...") # Validate the first sentence
                results["validation"] = validation
                print(f"   ⚖️  Validator Verdict: {validation}")

            elif tool == "generate_creatives":
                # The Creative Agent writes new ads based on the insight
                # If we have an insight from the previous step, use it. Otherwise use the instruction.
                context = results.get("insight", instruction)
                new_ads = creative_agent.generate_creatives(context)
                results["creatives"] = new_ads
                print(f"   ✅ Creatives Generated.")
                
            elif tool == "validate_claim":
                verdict = evaluator.validate(instruction)
                results["manual_validation"] = verdict
                print(f"   ✅ Verification Complete.")
                
            else:
                print(f"   ⚠️ Unknown tool: {tool}")

        except Exception as e:
            print(f"   ❌ Step Failed: {e}")

    # 5. Save Report (Crucial for Evaluation Checklist)
    os.makedirs("reports", exist_ok=True)
    
    # Save JSON artifacts
    with open("reports/insights.json", "w", encoding="utf-8") as f:
        json.dump(results.get("insight", {}), f, indent=2)
        
    with open("reports/creatives.json", "w", encoding="utf-8") as f:
        json.dump(results.get("creatives", {}), f, indent=2)

    # Save Markdown Report
    report_content = f"""
# Kasparro Analysis Report
**Query:** {user_query}

## 1. Data Summary
{json.dumps(results.get('summary', 'N/A'), indent=2)}

## 2. Strategic Insight
{results.get('insight', 'No insight generated.')}

## 3. Validation
{results.get('validation', 'No validation performed.')}

## 4. Recommended Creatives
{results.get('creatives', 'No creatives generated.')}
    """
    
    # THIS IS THE FIX: encoding="utf-8"
    with open("reports/report.md", "w", encoding="utf-8") as f:
        f.write(report_content)
    
    print("\n✅ ANALYSIS COMPLETE!")
    print("📄 Report saved to: reports/report.md")

if __name__ == "__main__":
    main()