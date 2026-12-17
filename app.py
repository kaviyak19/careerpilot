import streamlit as st
import pandas as pd
from datetime import date
from db import (
    create_tables, add_application, get_applications,
    update_application, delete_application, add_round, get_rounds,
    get_status_counts, get_round_counts,
)
from skills import compare_skills
from ai import explain_gaps

create_tables()

STATUSES = ["Applied", "Interview", "Offer", "Rejected"]

st.title("CareerPilot")
st.caption("Smart Job Application & Interview Tracker")

# ---------- Add new application ----------
st.subheader("Add a new application")

with st.form("add_form", clear_on_submit=True):
    company = st.text_input("Company")
    role = st.text_input("Role")
    date_applied = st.date_input("Date applied")
    status = st.selectbox("Status", STATUSES)
    notes = st.text_area("Notes")
    submitted = st.form_submit_button("Save")

if submitted:
    if company and role:
        add_application(company, role, str(date_applied), status, notes)
        st.success("Application saved!")
    else:
        st.error("Company and Role are required.")

# ---------- List ----------
st.subheader("Your applications")

rows = get_applications()
if not rows:
    st.info("No applications yet. Add your first one above.")
    st.stop()

df = pd.DataFrame(rows, columns=["ID", "Company", "Role", "Date Applied", "Status", "Notes"])
st.dataframe(df, use_container_width=True)

# ---------- Dashboard ----------
st.subheader("Dashboard")

total = len(rows)
status_counts = get_status_counts()
round_counts = get_round_counts()

responded = total - status_counts.get("Applied", 0)
response_rate = round(responded / total * 100)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Applications", total)
c2.metric("Interviews", status_counts.get("Interview", 0))
c3.metric("Rounds cleared", round_counts.get("Cleared", 0))
c4.metric("Response rate", f"{response_rate}%")

st.write("Applications by status")
st.bar_chart(pd.Series(status_counts))

# ---------- Manage one application ----------
st.subheader("Manage an application")

options = {f"{r[1]} - {r[2]} (ID {r[0]})": r for r in rows}
choice = st.selectbox("Select an application", list(options.keys()))
app_id, company, role, date_applied, status, notes = options[choice]

tab_edit, tab_rounds = st.tabs(["Edit / Delete", "Interview rounds"])

with tab_edit:
    with st.form("edit_form"):
        new_company = st.text_input("Company", value=company)
        new_role = st.text_input("Role", value=role)
        new_date = st.date_input("Date applied", value=date.fromisoformat(date_applied))
        new_status = st.selectbox("Status", STATUSES, index=STATUSES.index(status))
        new_notes = st.text_area("Notes", value=notes or "")
        if st.form_submit_button("Update"):
            update_application(app_id, new_company, new_role, str(new_date), new_status, new_notes)
            st.rerun()

    st.divider()
    confirm = st.checkbox("I want to delete this application")
    if st.button("Delete application", disabled=not confirm):
        delete_application(app_id)
        st.rerun()

with tab_rounds:
    with st.form("round_form", clear_on_submit=True):
        round_name = st.text_input("Round name (e.g., HR, Technical, GD)")
        round_date = st.date_input("Round date", key="round_date")
        result = st.selectbox("Result", ["Pending", "Cleared", "Not cleared"])
        round_notes = st.text_area("Notes (questions asked, feedback)")
        if st.form_submit_button("Add round"):
            if round_name:
                add_round(app_id, round_name, str(round_date), result, round_notes)
                st.rerun()
            else:
                st.error("Round name is required.")

    rounds = get_rounds(app_id)
    if rounds:
        st.dataframe(
            pd.DataFrame(rounds, columns=["Round", "Date", "Result", "Notes"]),
            use_container_width=True,
        )
    else:
        st.info("No rounds added for this application yet.")

# ---------- Job match ----------
st.subheader("Job description match")

my_skills = st.text_input(
    "Your skills (separate with commas)",
    value="python, java, sql, git",
)
job_description = st.text_area("Paste a job description here")

if st.button("Compare"):
    if job_description.strip():
        matched, missing = compare_skills(job_description, my_skills)
        total_required = len(matched) + len(missing)
        if total_required == 0:
            st.warning("No known skills found in this description.")
        else:
            score = round(len(matched) / total_required * 100)
            st.metric("Match score", f"{score}%")
            st.success("You have: " + (", ".join(matched) or "none"))
            st.error("To prepare: " + (", ".join(missing) or "nothing, great!"))
            if missing:
                with st.spinner("AI is preparing your tips..."):
                    st.write(explain_gaps(job_description, my_skills, missing))
    else:
        st.error("Please paste a job description.")