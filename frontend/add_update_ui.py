import streamlit as st
from datetime import datetime
import sys, os

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))
import db_helper


def add_update_tab():
    selected_date = st.date_input("Enter Date", datetime(2024, 8, 1), label_visibility="collapsed")

    try:
        existing_expenses = db_helper.fetch_expenses_for_date(selected_date)
    except Exception as e:
        st.error(f"Failed to retrieve expenses: {e}")
        existing_expenses = []

    categories = ["Rent", "Food", "Shopping", "Entertainment", "Other"]

    with st.form(key="expense_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.text("Amount")
        with col2:
            st.text("Category")
        with col3:
            st.text("Notes")

        expenses = []
        for i in range(5):
            if i < len(existing_expenses):
                amount = existing_expenses[i]['amount']
                category = existing_expenses[i]["category"]
                notes = existing_expenses[i]["notes"]
            else:
                amount = 0.0
                category = "Shopping"
                notes = ""

            col1, col2, col3 = st.columns(3)
            with col1:
                amount_input = st.number_input(label="Amount", min_value=0.0, step=1.0, value=float(amount),
                                                key=f"amount_{i}", label_visibility="collapsed")
            with col2:
                category_input = st.selectbox(label="Category", options=categories, index=categories.index(category),
                                               key=f"category_{i}", label_visibility="collapsed")
            with col3:
                notes_input = st.text_input(label="Notes", value=notes, key=f"notes_{i}", label_visibility="collapsed")

            expenses.append({
                'amount': amount_input,
                'category': category_input,
                'notes': notes_input
            })

        submit_button = st.form_submit_button()
        if submit_button:
            filtered_expenses = [expense for expense in expenses if expense['amount'] > 0]
            try:
                db_helper.delete_expenses_for_date(selected_date)
                for expense in filtered_expenses:
                    db_helper.insert_expense(selected_date, expense['amount'], expense['category'], expense['notes'])
                st.success("Expenses updated successfully!")
            except Exception as e:
                st.error(f"Failed to update expenses: {e}")