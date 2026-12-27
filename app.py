
import streamlit as st
import pandas as pd
from datetime import date

from database import (
    create_database,
    get_information,
    add_information,
    update_information,
    delete_information
)

st.set_page_config(
    page_title="Financial Tracker",
    page_icon="💰",
    layout="wide"
)

create_database()

st.title("Personal Finance Tracker")
st.caption("Track your income, expenses and financial balance.")

# Load transactions
df = pd.DataFrame(
    get_information(),
    columns=[
        "id", "date", "description",
        "category", "amount", "type"
    ]
)

# Calculate financial summary
income = df.loc[df["type"] == "Income", "amount"].sum()
expenses = df.loc[df["type"] == "Expense", "amount"].sum()
balance = income - expenses

# Display summary
col1, col2, col3 = st.columns(3)

col1.metric("Total Income", f"€{income:,.2f}")
col2.metric("Total Expenses", f"€{expenses:,.2f}")
col3.metric("Balance", f"€{balance:,.2f}")

st.divider()

# Add a transaction
st.sidebar.header("Add Transaction")

with st.sidebar.form("add_transaction", clear_on_submit=True):

    transaction_date = st.date_input("Date", value=date.today())

    description = st.text_input("Description")

    transaction_type = st.selectbox(
        "Transaction Type",
        ["Expense", "Income"]
    )

    category = st.selectbox(
        "Category",
        [
            "Housing",
            "Food",
            "Transport",
            "Entertainment",
            "Shopping",
            "Health",
            "Salary",
            "Other"
        ]
    )

    amount = st.number_input(
        "Amount (€)",
        min_value=0.0,
        step=0.01,
        format="%.2f"
    )

    submitted = st.form_submit_button("Add Transaction")

    if submitted:
        if not description.strip():
            st.error("Please enter a description.")

        elif amount <= 0:
            st.error("Amount must be greater than zero.")

        else:
            add_information(
                transaction_date.isoformat(),
                description.strip(),
                category,
                amount,
                transaction_type
            )

            st.rerun()

# Analytics
st.header("Financial Overview")

if not df.empty:

    expense_df = df[df["type"] == "Expense"]

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Expenses by Category")

        if not expense_df.empty:
            category_totals = (
                expense_df.groupby("category")["amount"].sum()
            )

            st.bar_chart(category_totals)

        else:
            st.info("No expenses recorded.")

    with col2:
        st.subheader("Income vs Expenses")

        summary = pd.DataFrame({
            "Type": ["Income", "Expenses"],
            "Amount": [income, expenses]
        })

        st.bar_chart(
            summary,
            x="Type",
            y="Amount"
        )

else:
    st.info("Add your first transaction to see your analytics.")

st.divider()

# Transaction history
st.header("Transaction History")

if not df.empty:

    st.dataframe(
        df.drop(columns=["id"]),
        hide_index=True,
        use_container_width=True
    )

else:
    st.info("No transactions recorded yet.")
