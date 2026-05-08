import streamlit as st
import pandas as pd
from resume_parser import extract_text
from scorer import calculate_score, get_status
from email_sender import send_email
from datetime import datetime, timedelta
import os

st.title("Agentic AI Resume Analyzer")

# Inputs
job_description = st.text_area("Enter Job Description")
candidate_name = st.text_input("Candidate Name")
candidate_email = st.text_input("Candidate Email")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf", "docx"])

# Process Resume
if st.button("Analyze Resume"):

    if uploaded_file and job_description and candidate_email:

        resume_text = extract_text(uploaded_file)

        # Debug check (remove later if needed)
        if len(resume_text) < 50:
            st.error("Resume text not extracted properly.")
        else:
            score = calculate_score(resume_text, job_description)
            status = get_status(score)

            st.subheader("Match Score")
            st.write(f"{score}%")

            # Status display
            if status == "Shortlisted":
                st.success("Candidate Shortlisted")

                interview_date = (datetime.now() + timedelta(days=2)).strftime("%d-%m-%Y 10:00 AM")
                send_email(candidate_email, candidate_name, score, interview_date, status)

                st.info(f"Interview Scheduled: {interview_date}")
                st.success("Email Sent")

            else:
                st.error("Candidate Rejected")
                send_email(candidate_email, candidate_name, score, status=status)

            # Save data
            data = {
                "Name": candidate_name,
                "Email": candidate_email,
                "Score": score,
                "Status": status,
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M")
            }

            df = pd.DataFrame([data])

            if os.path.exists("candidates.csv"):
                old_df = pd.read_csv("candidates.csv")
                df = pd.concat([old_df, df], ignore_index=True)

            df.to_csv("candidates.csv", index=False)

    else:
        st.warning("Please fill all fields and upload resume.")

# HR Dashboard
st.header("HR Dashboard")

if os.path.exists("candidates.csv"):
    dashboard_df = pd.read_csv("candidates.csv")

    st.dataframe(dashboard_df)

    st.write("Total Candidates:", dashboard_df.shape[0])
    st.write("Shortlisted:", dashboard_df[dashboard_df["Status"]=="Shortlisted"].shape[0])
    st.write("Rejected:", dashboard_df[dashboard_df["Status"]=="Rejected"].shape[0])

    # Filter option
    filter_option = st.selectbox("Filter Candidates", ["All", "Shortlisted", "Rejected"])

    if filter_option != "All":
        filtered_df = dashboard_df[dashboard_df["Status"] == filter_option]
        st.dataframe(filtered_df)

else:
    st.write("No data available yet.")
