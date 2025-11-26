\# Self-Review: Kasparro Agentic System



\## 1. Architecture Decisions

\- \*\*Multi-Agent Design:\*\* I separated the system into 5 distinct agents (`Planner`, `Data`, `Insight`, `Evaluator`, `Creative`). This follows the \*\*Single Responsibility Principle\*\*—the calculator doesn't try to write ads, and the poet doesn't try to do math.

\- \*\*Strict Evaluator:\*\* The `EvaluatorAgent` is designed as a safety rail. In my final test run, it correctly rejected a claim because the code failed (due to a missing column). This proves the system prefers \*\*failing safely\*\* over hallucinating an answer.



\## 2. Trade-offs

\- \*\*Pandas vs SQL:\*\* I chose Pandas for this assignment because the dataset (4,500 rows) fits easily in memory. For a production scale (millions of rows), I would refactor `DataAgent` to generate SQL queries instead.

\- \*\*Cost vs Performance:\*\* I defaulted to `gpt-4o-mini` to keep costs low/free. While effective, it sometimes misses subtle data nuances that `gpt-4o` would catch.



\## 3. Future Improvements

\- \*\*Retry Mechanism:\*\* Currently, if the Planner generates bad JSON, the system stops. I would add a "Retry Loop" to ask the LLM to fix its own format errors.

\- \*\*Memory:\*\* The system is stateless. Adding a database to remember past successful ads would improve the Creative Agent over time.

