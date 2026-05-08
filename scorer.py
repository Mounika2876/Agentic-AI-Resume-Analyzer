import re

def calculate_score(resume_text, job_description):

    resume_text = resume_text.lower()
    job_description = job_description.lower()

    jd_words = set(re.findall(r'\b\w+\b', job_description))
    resume_words = set(re.findall(r'\b\w+\b', resume_text))

    # Remove small/common words
    jd_words = {word for word in jd_words if len(word) > 2}

    if len(jd_words) == 0:
        return 0

    matched_words = jd_words.intersection(resume_words)

    score = (len(matched_words) / len(jd_words)) * 100

    return round(score)


def get_status(score):
    if score >= 40:
        return "Shortlisted"
    else:
        return "Rejected"
