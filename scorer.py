def calculate_score(jd_skills, resume_text):

    score = 0

    for skill in jd_skills:
        if skill.lower() in resume_text.lower():
            score += 1

    percentage = (score / len(jd_skills)) * 100

    return round(percentage)