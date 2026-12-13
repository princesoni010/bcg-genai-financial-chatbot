# Rule-Based Financial Chatbot Prototype (BCG GenAI Simulation)

## 1. Overview & How It Works
This prototype implements a **rule-based financial chatbot** (`financial_chatbot.py`) built in Python using `pandas` and conditional `if-elif-else` logic. It reads standardized SEC Form 10-K financial data (`financial_data.csv`, in USD millions) covering **Microsoft**, **Tesla**, and **Apple** across fiscal years **2023, 2024, and 2025**, pre-computes Year-over-Year (`YoY`) percentage changes, and returns immediate, deterministic financial insights for predefined user queries.

## 2. Supported Predefined Queries
The chatbot currently supports 13 predefined queries across the three companies:
- **Total Revenue (FY 2025 & YoY Growth):**
  - `"What is Microsoft's total revenue?"`
  - `"What is Tesla's total revenue?"`
  - `"What is Apple's total revenue?"`
- **Net Income Change Over the Last Year (FY 2024 to FY 2025):**
  - `"How has Microsoft's net income changed over the last year?"`
  - `"How has Tesla's net income changed over the last year?"`
  - `"How has Apple's net income changed over the last year?"`
- **Cash Flow from Operating Activities (FY 2025 & YoY Growth):**
  - `"What is Microsoft's cash flow from operating activities?"`
  - `"What is Tesla's cash flow from operating activities?"`
  - `"What is Apple's cash flow from operating activities?"`
- **Balance Sheet Snapshot (FY 2025 Total Assets & Total Liabilities):**
  - `"What are Microsoft's total assets and liabilities?"`
  - `"What are Tesla's total assets and liabilities?"`
  - `"What are Apple's total assets and liabilities?"`
- **Cross-Company Comparison:**
  - `"Which company had the highest total revenue in 2025?"`

## 3. Files Included in This Package
- `financial_chatbot.py` — Main Python chatbot script with `simple_chatbot()`, automated test runner `run_demo_tests()`, and interactive CLI loop.
- `financial_data.csv` — Standardized 2023–2025 SEC 10-K dataset (USD in millions) for Microsoft, Tesla, and Apple.
- `test_results.txt` — Captured execution log testing all 13 predefined queries plus 1 fallback test for an unsupported query.
- `README.md` — Documentation summarizing architecture, supported queries, and limitations.

## 4. Limitations & Future Improvements
1. **Exact String Matching:** The rule-based `if-elif-else` router requires exact phrasing and capitalization; minor variations or typos trigger the fallback message (`"Sorry, I can only provide information on predefined queries..."`).
2. **Static Historical Scope:** Answers are restricted to FY 2023–2025 10-K figures for Microsoft, Tesla, and Apple stored in `financial_data.csv` rather than live market feeds or quarterly 10-Q filings.
3. **No Multi-Turn Context or Forecasting:** The prototype does not maintain conversational memory across follow-up questions or generate predictive financial forecasts. Integrating an NLP intent classifier or LLM retrieval layer (RAG) would address these limitations in production.
