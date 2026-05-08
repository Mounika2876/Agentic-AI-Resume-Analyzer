import streamlit as st

def send_email(to_email, name, score, interview_date=None, status=""):

    st.markdown("## 📧 Email Preview")

    if status == "Shortlisted":

        subject = "Interview Invitation - Resume Shortlisted"

        body = f"""
Dear {name},

Congratulations!

Your resume has been shortlisted with a match score of {score}%.

Interview Details:
Date & Time: {interview_date}

Please be available at the scheduled time.

Best Regards,  
HR Team
"""

    else:

        subject = "Application Status Update"

        body = f"""
Dear {name},

Thank you for your interest.

After reviewing your resume, we regret to inform you that your profile was not shortlisted.

Match Score: {score}%

We encourage you to apply again in the future.

Best Regards,  
HR Team
"""

    # Professional email preview box
    st.info(f"To: {to_email}")
    st.success(f"Subject: {subject}")

    st.text_area("Email Content", body, height=250)

    st.success("✅ Email Generated Successfully (Simulation Mode)")
