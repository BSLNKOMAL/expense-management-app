import streamlit as st
from datetime import datetime
import pandas as pd
import sys, os

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))
import db_helper


def analytics_tab():
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1))
    with col2:
        end_date = st.date_input("End Date", datetime(2024, 8, 5))

    if st.button("Get Analytics"):
        try:
            data_rows = db_helper.fetch_expense_summary(start_date, end_date)
        except Exception as e:
            st.error(f"Failed to retrieve analytics: {e}")
            return

        total = sum(row['total'] for row in data_rows)

        data = {
            "Category": [row['category'] for row in data_rows],
            "Total": [row['total'] for row in data_rows],
            "Percentage": [(row['total'] / total * 100) if total else 0 for row in data_rows]
        }

        df = pd.DataFrame(data)
        df_sorted = df.sort_values(by="Percentage", ascending=False)

        st.title("Expense Breakdown By Category")
        st.bar_chart(data=df_sorted.set_index("Category")['Percentage'], use_container_width=True)

        df_sorted["Total"] = df_sorted["Total"].map("{:.2f}".format)
        df_sorted["Percentage"] = df_sorted["Percentage"].map("{:.2f}".format)
        st.table(df_sorted)