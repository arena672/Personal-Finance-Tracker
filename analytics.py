import pandas as pd


def calculate_summary(df):
    """
    Calculate total income, total expense, and net balance.
    """

    if df.empty:
        return 0, 0, 0

    total_income = df[df["Type"] == "Income"]["Amount"].sum()

    total_expense = df[df["Type"] == "Expense"]["Amount"].sum()

    balance = total_income - total_expense

    return total_income, total_expense, balance


def category_summary(df, transaction_type):
    """
    Returns category-wise summary for Income or Expense.
    """

    filtered_df = df[df["Type"] == transaction_type]

    if filtered_df.empty:
        return pd.DataFrame(columns=["Category", "Amount"])

    summary = (
        filtered_df
        .groupby("Category", as_index=False)["Amount"]
        .sum()
        .sort_values(by="Amount", ascending=False)
    )

    return summary

def monthly_summary(df, transaction_type):

    filtered_df = df[df["Type"] == transaction_type].copy()

    if filtered_df.empty:
        return pd.DataFrame(columns=["Month", "Amount"])

    filtered_df["Date"] = pd.to_datetime(filtered_df["Date"])
    filtered_df["Month"] = filtered_df["Date"].dt.to_period("M").astype(str)

    return (
        filtered_df
        .groupby("Month", as_index=False)["Amount"]
        .sum()
        .sort_values("Month")
    )