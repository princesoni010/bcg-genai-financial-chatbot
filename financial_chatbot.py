import pandas as pd


def load_financial_data(csv_path="financial_data.csv"):
    """Load the 2023-2025 10-K dataset and compute YoY percentage changes."""
    df = pd.read_csv(csv_path)
    df = df.sort_values(["Company", "Year"]).reset_index(drop=True)
    df["Revenue Growth (%)"] = (df.groupby("Company")["Total Revenue"].pct_change() * 100).round(2)
    df["Net Income Growth (%)"] = (df.groupby("Company")["Net Income"].pct_change() * 100).round(2)
    df["Operating Cash Flow Growth (%)"] = (
        df.groupby("Company")["Cash Flow from Operating Activities"].pct_change() * 100
    ).round(2)
    return df


DF = load_financial_data()


def get_row(company, year):
    sub = DF[(DF["Company"] == company) & (DF["Year"] == year)]
    return sub.iloc[0]


def simple_chatbot(user_query):
    """Rule-based financial chatbot answering predefined queries for Microsoft, Tesla, and Apple (2023-2025)."""
    q = user_query.strip()

    # Predefined Queries: Total Revenue (FY 2025 & YoY Growth)
    if q == "What is Microsoft's total revenue?":
        r25 = get_row("Microsoft", 2025)
        return f"Microsoft's total revenue in FY 2025 was ${int(r25['Total Revenue']):,} million (up {r25['Revenue Growth (%)']}% YoY from FY 2024)."

    elif q == "What is Tesla's total revenue?":
        r25 = get_row("Tesla", 2025)
        return f"Tesla's total revenue in FY 2025 was ${int(r25['Total Revenue']):,} million (a {r25['Revenue Growth (%)']}% YoY change from FY 2024)."

    elif q == "What is Apple's total revenue?":
        r25 = get_row("Apple", 2025)
        return f"Apple's total revenue in FY 2025 was ${int(r25['Total Revenue']):,} million (up {r25['Revenue Growth (%)']}% YoY from FY 2024)."

    # Predefined Queries: Net Income Change Over the Last Year (FY 2024 -> FY 2025)
    elif q == "How has Microsoft's net income changed over the last year?":
        r24, r25 = get_row("Microsoft", 2024), get_row("Microsoft", 2025)
        diff = int(r25["Net Income"] - r24["Net Income"])
        return (
            f"Microsoft's net income increased by ${diff:,} million (+{r25['Net Income Growth (%)']}% YoY), "
            f"rising from ${int(r24['Net Income']):,} million in FY 2024 to ${int(r25['Net Income']):,} million in FY 2025."
        )

    elif q == "How has Tesla's net income changed over the last year?":
        r24, r25 = get_row("Tesla", 2024), get_row("Tesla", 2025)
        diff = int(r25["Net Income"] - r24["Net Income"])
        return (
            f"Tesla's net income decreased by ${abs(diff):,} million ({r25['Net Income Growth (%)']}% YoY), "
            f"falling from ${int(r24['Net Income']):,} million in FY 2024 to ${int(r25['Net Income']):,} million in FY 2025."
        )

    elif q == "How has Apple's net income changed over the last year?":
        r24, r25 = get_row("Apple", 2024), get_row("Apple", 2025)
        diff = int(r25["Net Income"] - r24["Net Income"])
        return (
            f"Apple's net income increased by ${diff:,} million (+{r25['Net Income Growth (%)']}% YoY), "
            f"rising from ${int(r24['Net Income']):,} million in FY 2024 to ${int(r25['Net Income']):,} million in FY 2025."
        )

    # Predefined Queries: Operating Cash Flow
    elif q == "What is Microsoft's cash flow from operating activities?":
        r25 = get_row("Microsoft", 2025)
        return (
            f"Microsoft's cash flow from operating activities in FY 2025 was ${int(r25['Cash Flow from Operating Activities']):,} million "
            f"(+{r25['Operating Cash Flow Growth (%)']}% YoY)."
        )

    elif q == "What is Tesla's cash flow from operating activities?":
        r25 = get_row("Tesla", 2025)
        return (
            f"Tesla's cash flow from operating activities in FY 2025 was ${int(r25['Cash Flow from Operating Activities']):,} million "
            f"({r25['Operating Cash Flow Growth (%)']}% YoY)."
        )

    elif q == "What is Apple's cash flow from operating activities?":
        r25 = get_row("Apple", 2025)
        return (
            f"Apple's cash flow from operating activities in FY 2025 was ${int(r25['Cash Flow from Operating Activities']):,} million "
            f"({r25['Operating Cash Flow Growth (%)']}% YoY)."
        )

    # Predefined Queries: Balance Sheet Summary (Total Assets & Total Liabilities in FY 2025)
    elif q == "What are Microsoft's total assets and liabilities?":
        r25 = get_row("Microsoft", 2025)
        return (
            f"In FY 2025, Microsoft reported Total Assets of ${int(r25['Total Assets']):,} million "
            f"and Total Liabilities of ${int(r25['Total Liabilities']):,} million."
        )

    elif q == "What are Tesla's total assets and liabilities?":
        r25 = get_row("Tesla", 2025)
        return (
            f"In FY 2025, Tesla reported Total Assets of ${int(r25['Total Assets']):,} million "
            f"and Total Liabilities of ${int(r25['Total Liabilities']):,} million."
        )

    elif q == "What are Apple's total assets and liabilities?":
        r25 = get_row("Apple", 2025)
        return (
            f"In FY 2025, Apple reported Total Assets of ${int(r25['Total Assets']):,} million "
            f"and Total Liabilities of ${int(r25['Total Liabilities']):,} million."
        )

    # Predefined Query: Cross-Company Comparison
    elif q == "Which company had the highest total revenue in 2025?":
        df25 = DF[DF["Year"] == 2025].sort_values("Total Revenue", ascending=False)
        top = df25.iloc[0]
        ranking = ", ".join(
            f"{row['Company']} (${int(row['Total Revenue']):,}M)" for _, row in df25.iterrows()
        )
        return f"{top['Company']} had the highest total revenue in FY 2025 at ${int(top['Total Revenue']):,} million. Full ranking: {ranking}."

    # Fallback for unrecognized queries
    else:
        return (
            "Sorry, I can only provide information on predefined queries. "
            "Try asking about total revenue, net income changes, operating cash flow, or total assets and liabilities "
            "for Microsoft, Tesla, or Apple."
        )


def run_demo_tests():
    test_queries = [
        "What is Microsoft's total revenue?",
        "What is Tesla's total revenue?",
        "What is Apple's total revenue?",
        "How has Microsoft's net income changed over the last year?",
        "How has Tesla's net income changed over the last year?",
        "How has Apple's net income changed over the last year?",
        "What is Microsoft's cash flow from operating activities?",
        "What is Tesla's cash flow from operating activities?",
        "What is Apple's cash flow from operating activities?",
        "What are Microsoft's total assets and liabilities?",
        "What are Tesla's total assets and liabilities?",
        "What are Apple's total assets and liabilities?",
        "Which company had the highest total revenue in 2025?",
        "What will Apple's stock price be in 2027?",
    ]
    lines = ["=== FINANCIAL CHATBOT DEMONSTRATION & TEST RESULTS ==="]
    for idx, query in enumerate(test_queries, start=1):
        response = simple_chatbot(query)
        lines.append("\n[Test " + str(idx) + "] User: " + query)
        lines.append("[Test " + str(idx) + "] Bot : " + response)
    return "\n".join(lines)


if __name__ == "__main__":
    print(run_demo_tests())
    print("\n--- Interactive Mode (type 'exit' to quit) ---")
    while True:
        user_input = input("\nAsk a financial question: ")
        if user_input.strip().lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        print("Chatbot:", simple_chatbot(user_input))
