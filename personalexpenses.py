import streamlit as st
import pandas as pd

# Store transactions
if "transactions" not in st.session_state:
    st.session_state.transactions = []

# Sidebar Navigation
menu = st.sidebar.radio(
    "Select Pages",
    ["home", "view transaction", "add transaction", "summary"]
)


if menu == "home":
    st.title("₹ Personal Expense Tracker")
    st.write("This application is Personal day to day expenses tracker")

    st.header("Features")
    st.write("*Income Details")
    st.write("*Expenses Details")
    st.write("*View Transactions")
    st.write("*Remaining Balance")
    st.write("*Category-wise Expense Spending")

# ADD TRANSACTION
elif menu == "add transaction":
    st.header("Add Transaction")

    t_type = st.selectbox("Type", ["Income", "Expense"])
    category = st.text_input("Category")
    amount = st.number_input("Amount", min_value=0.0)
    date = st.date_input("Transaction Date")
    description = st.text_input("Description")

    if st.button("Add"):
        transaction = {
            "type": t_type,
            "category": category,
            "amount": amount,
            "date": date,
            "description": description
        }

        st.session_state.transactions.append(transaction)
        st.success("Transaction Added")

# VIEW TRANSACTION
elif menu == "view transaction":
    st.header("All Transactions")
    df = pd.DataFrame(st.session_state.transactions)
    st.dataframe(df)

    #for t in st.session_state.transactions:
        #st.write(t)

# SUMMARY
elif menu == "summary":
    st.header("Summary")

    income = 0
    expense = 0

    for t in st.session_state.transactions:
        if t["type"] == "Income":
            income += t["amount"]
        else:
            expense += t["amount"]

    balance = income - expense

    st.write(f"Total Income: {income}")
    st.write(f"Total Expense: {expense}")
    st.write(f"Balance: {balance}")