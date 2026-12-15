import streamlit as st
import pandas as pd
from db import create_tables, add_application, get_applications

create_tables()

st.title("CareerPilot")
st.caption("Smart Job Application & Interview Tracker")

st.subheader("Add a new application")

with st.form("add_form", clear_on_submit=True):
    company = st.text_input("Company")
    role = st.text_input("Role")
    date_applied = st.date_input("Date applied")
    status = st.selectbox("Status", ["Applied", "Interview", "Offer", "Rejected"])
    notes = st.text_area("Notes")
    submitted = st.form_submit_button("Save")

if submitted:
    if company and role:
        add_application(company, role, str(date_applied), status, notes)
        st.success("Application saved!")
    else:
        st.error("Company and Role are required.")

st.subheader("Your applications")

rows = get_applications()
if rows:
    df = pd.DataFrame(rows, columns=["ID", "Company", "Role", "Date Applied", "Status", "Notes"])
    st.dataframe(df, use_container_width=True)
else:
    st.info("No applications yet. Add your first one above.")