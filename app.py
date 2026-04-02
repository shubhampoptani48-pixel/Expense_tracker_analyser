import streamlit as st
import csv
from datetime import datetime
import os
import pandas as pd

FILE_NAME = "kharcha.csv"

# Ensure correct CSV structure
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Amount", "Category", "Date", "Description"])


# ---------------- LOAD ----------------
def load_expenses():
    data = []

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                data.append({
                    "Amount": float(row["Amount"]),
                    "Category": row["Category"],
                    "Date": row["Date"],
                    "Description": row["Description"]
                })
            except:
                continue

    return pd.DataFrame(data)


# ---------------- ADD ----------------
def add_expense(amount, category, date, desc):
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([amount, category, date, desc])


# ---------------- UI ----------------
st.title("💰 Expense Tracker")

menu = st.sidebar.selectbox("Menu", [
    "Add Expense",
    "View Data",
    "Analysis"
])


# ---------------- ADD UI ----------------
if menu == "Add Expense":
    st.subheader("Add New Expense")

    amount = st.number_input("Amount", min_value=0.0)
    category = st.text_input("Category")
    date = st.date_input("Date")
    desc = st.text_input("Description")

    if st.button("Add"):
        add_expense(amount, category, date, desc)
        st.success("Expense Added!")


# ---------------- VIEW ----------------
elif menu == "View Data":
    df = load_expenses()
    st.subheader("All Expenses")

    if not df.empty:
        st.dataframe(df)
    else:
        st.warning("No data found")


# ---------------- ANALYSIS ----------------
elif menu == "Analysis":
    df = load_expenses()

    if df.empty:
        st.warning("No data to analyze")
    else:
        st.subheader("Summary")

        total = df["Amount"].sum()
        st.write(f"### Total Expenses: ₹{total}")

        st.subheader("Category Breakdown")
        st.bar_chart(df.groupby("Category")["Amount"].sum())