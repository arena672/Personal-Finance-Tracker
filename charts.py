import plotly.express as px


def expense_pie_chart(expense_summary):

    fig = px.pie(
        expense_summary,
        names="Category",
        values="Amount",
        title="Expense Distribution"
    )

    return fig


def expense_bar_chart(expense_summary):

    fig = px.bar(
        expense_summary,
        x="Category",
        y="Amount",
        title="Category-wise Expenses"
    )

    return fig
