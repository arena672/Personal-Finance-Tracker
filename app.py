import streamlit as st
import pandas as pd

from crud import add_transaction, get_all_transactions
from analytics import calculate_summary, category_summary
from charts import expense_pie_chart, expense_bar_chart
from crud import update_transaction, delete_transaction
from analytics import monthly_summary
from datetime import datetime

# ==================================================
# PAGE TITLE
# ==================================================

st.title("💰 Personal Finance Tracker")

# ==================================================
# FETCH DATA FROM DATABASE
# ==================================================

transactions = get_all_transactions()

df = pd.DataFrame(
    transactions,
    columns=[
        "ID",
        "Type",
        "Category",
        "Amount",
        "Date",
        "Description"
    ]
)

# ==================================================
# DASHBOARD METRICS
# ==================================================

st.header("Dashboard")

total_income, total_expense, balance = calculate_summary(df)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Income",
        f"₹ {total_income:,.2f}"
    )

with col2:
    st.metric(
        "Total Expense",
        f"₹ {total_expense:,.2f}"
    )

with col3:
    st.metric(
        "Net Balance",
        f"₹ {balance:,.2f}"
    )

st.divider()

st.header("Monthly Analytics")

monthly_income = monthly_summary(df, "Income")
monthly_expense = monthly_summary(df, "Expense")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Monthly Income")

    st.dataframe(
        monthly_income,
        use_container_width=True
    )

with col2:

    st.subheader("Monthly Expense")

    st.dataframe(
        monthly_expense,
        use_container_width=True
    )

st.divider()

# ==================================================
# ADD NEW TRANSACTION
# ==================================================

st.header("Add New Transaction")

transaction_type = st.radio(
    "Transaction Type",
    ["Income", "Expense"]
)

category = st.text_input("Category")

amount = st.number_input(
    "Amount",
    min_value=0.0,
    step=1.0
)

date = st.date_input("Date")

description = st.text_area("Description")

if st.button("Add Transaction"):

    if category.strip() == "":
        st.error("Category cannot be empty!")

    elif amount <= 0:
        st.error("Amount must be greater than zero!")

    else:

        add_transaction(
            transaction_type,
            category,
            amount,
            date,
            description
        )

        st.success("Transaction Added Successfully!")

st.divider()

# ==================================================
# CATEGORY-WISE ANALYSIS
# ==================================================

st.header("Category-wise Analysis")

expense_summary = category_summary(df, "Expense")
income_summary = category_summary(df, "Income")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Expense Summary")

    if expense_summary.empty:
        st.info("No expense transactions available.")
    else:
        st.dataframe(
            expense_summary,
            use_container_width=True
        )

with col2:

    st.subheader("Income Summary")

    if income_summary.empty:
        st.info("No income transactions available.")
    else:
        st.dataframe(
            income_summary,
            use_container_width=True
        )

st.divider()

# ==================================================
# VISUALIZATIONS
# ==================================================

st.header("Expense Visualization")

if not expense_summary.empty:

    pie_chart = expense_pie_chart(expense_summary)
    st.plotly_chart(
        pie_chart,
        use_container_width=True
    )

    bar_chart = expense_bar_chart(expense_summary)
    st.plotly_chart(
        bar_chart,
        use_container_width=True
    )

else:

    st.info("No expense data available to visualize.")

st.divider()

# ==================================================
# TRANSACTION HISTORY
# ==================================================

st.header("Filter Transactions")

filtered_df = df.copy()

col1, col2 = st.columns(2)

with col1:

    transaction_filter = st.selectbox(
        "Transaction Type",
        ["All", "Income", "Expense"]
    )

with col2:

    categories = sorted(df["Category"].unique().tolist())

    categories.insert(0, "All")

    category_filter = st.selectbox(
        "Category",
        categories
    )

if transaction_filter != "All":

    filtered_df = filtered_df[
        filtered_df["Type"] == transaction_filter
    ]

if category_filter != "All":

    filtered_df = filtered_df[
        filtered_df["Category"] == category_filter
    ]

st.divider()

st.header("Transaction History")

st.dataframe(
    filtered_df,
    use_container_width=True
)

csv = filtered_df.to_csv(index=False)

if not filtered_df.empty:

    today = datetime.now().strftime("%Y-%m-%d")

    csv = filtered_df.to_csv(index=False)

    st.download_button(
        "Download CSV",
        csv,
        "transactions.csv",
        "text/csv"
    )

else:

    st.info("No data available for download.")

st.divider()

st.header("Update Transaction")

if not df.empty:

    transaction_ids = df["ID"].tolist()

    selected_id = st.selectbox(
        "Select Transaction ID",
        transaction_ids
    )

    selected_transaction = df[
        df["ID"] == selected_id
    ].iloc[0]

    updated_type = st.radio(
        "Transaction Type",
        ["Income", "Expense"],
        index=0 if selected_transaction["Type"] == "Income" else 1,
        key="update_type"
    )
    updated_category = st.text_input(
        "Category",
        value=selected_transaction["Category"],
        key="update_category"
    )
    updated_amount = st.number_input(
        "Amount",
        value=float(selected_transaction["Amount"]),
        min_value=0.0,
        step=1.0,
        key="update_amount"
    )
    updated_date = st.date_input(
        "Date",
        value=selected_transaction["Date"],
        key="update_date"
    )
    updated_description = st.text_area(
        "Description",
        value=selected_transaction["Description"],
        key="update_description"
    )

    if st.button("Update Transaction"):
        if updated_category.strip() == "":
            st.error("Category cannot be empty!")

        elif updated_amount <= 0:
            st.error("Amount must be greater than zero!")

        else:
            update_transaction(
                selected_id,
                updated_type,
                updated_category,
                updated_amount,
                updated_date,
                updated_description
            )
            st.success("Transaction Updated Successfully!")

            st.rerun()
else:
    st.info("No transactions available to update.")

st.divider()

st.header("🗑️ Delete Transaction")

if not df.empty:

    transaction_ids = df["ID"].tolist()

    selected_delete_id = st.selectbox(
        "Select Transaction to Delete",
        transaction_ids,
        key="delete_id"
    )

    selected_delete = df[
        df["ID"] == selected_delete_id
    ].iloc[0]

    st.write("### Selected Transaction")

    st.write(selected_delete)

    if st.button(
        "Delete Transaction",
        key="delete_button"
    ):

        delete_transaction(selected_delete_id)

        st.success("Transaction Deleted Successfully!")

        st.rerun()

else:

    st.info("No transactions available.")

