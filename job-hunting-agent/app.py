import os
import csv
from datetime import datetime

# Folders
JOB_DIR = "input_jobs"
RESUME_DIR = "input_resumes"
KB_DIR = "input_kb"
OUTPUT_DIR = "outputs"
TRACKER_DIR = "tracker"

KEYWORDS = [
    "python", "machine learning", "sql", "api", "git",
    "pandas", "numpy", "flask", "deep learning",
    "communication", "problem solving", "oop"
]

def ensure_folders():
    for folder in [JOB_DIR, RESUME_DIR, KB_DIR, OUTPUT_DIR, TRACKER_DIR]:
        os.makedirs(folder, exist_ok=True)

def read_text_files(folder):
    text = ""
    count = 0
    if not os.path.exists(folder):
        return text, count
    for file in os.listdir(folder):
        if file.endswith(".txt"):
            with open(os.path.join(folder, file), "r", encoding="utf-8") as f:
                text += f"\n--- {file} ---\n"
                text += f.read()
                count += 1
    return text, count

def save_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def extract_keywords(text):
    text = text.lower()
    return [k for k in KEYWORDS if k in text]

def compare_skills(job, resume):
    matched = [s for s in job if s in resume]
    missing = [s for s in job if s not in resume]
    score = round((len(matched) / len(job)) * 100, 2) if job else 0
    return matched, missing, score

def job_analysis_report(job_skills):
    report = "Job Analysis Report\n===================\n\n"
    for s in job_skills:
        report += f"- {s}\n"
    return report

def skill_gap_report(matched, missing, score):
    report = f"Skill Gap Report\n================\n\nMatch Score: {score}%\n\n"
    report += "Matched Skills:\n"
    for m in matched:
        report += f"- {m}\n"
    report += "\nMissing Skills:\n"
    for m in missing:
        report += f"- {m}\n"
    return report

def resume_suggestions(job_skills, missing):
    text = "Tailored Resume Suggestions\n===========================\n\n"
    for s in job_skills:
        text += f"- Add/improve experience related to {s}\n"
    text += "\nSkills to improve:\n"
    for m in missing:
        text += f"- {m}\n"
    return text

def interview_questions(job_skills, kb_text):
    text = "Interview Questions\n===================\n\n"
    text += "Technical:\n"
    for s in job_skills:
        text += f"- Explain {s}\n"
        text += f"- How have you used {s}?\n"
    text += "\nHR Questions:\n- Tell me about yourself\n- Why should we hire you?\n"
    text += "\nFrom KB:\n"
    for line in kb_text.split("\n")[:5]:
        if line.strip():
            text += f"- Explain: {line}\n"
    return text

def create_tracker():
    path = os.path.join(TRACKER_DIR, "applications.csv")
    if not os.path.exists(path):
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "application_id","company","role","source","status",
                "applied_date","interview_date","follow_up_date",
                "next_action","notes"
            ])
            writer.writerow([
                "APP-001","Sample Company","AI Intern","LinkedIn",
                "Not Applied","","","","Tailor resume","Sample row"
            ])
    return path

def generate_reminders():
    path = os.path.join(TRACKER_DIR, "applications.csv")
    output = "Application Reminders\n=====================\n\n"
    if not os.path.exists(path):
        return "No tracker found."
    with open(path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            status = row["status"].lower()
            if status == "interview scheduled":
                output += f"- {row['application_id']}: Interview at {row['company']} on {row['interview_date']}. Next: {row['next_action']}\n"
            elif status == "not applied":
                output += f"- {row['application_id']}: Apply to {row['company']}\n"
            elif status == "applied":
                output += f"- {row['application_id']}: Follow up on {row['follow_up_date']}\n"
    return output

def run_agent():
    ensure_folders()
    job_text, jc = read_text_files(JOB_DIR)
    res_text, rc = read_text_files(RESUME_DIR)
    kb_text, kc = read_text_files(KB_DIR)

    if jc == 0 or rc == 0:
        print("Add .txt files to input_jobs and input_resumes first.")
        return

    job_skills = extract_keywords(job_text)
    res_skills = extract_keywords(res_text)
    matched, missing, score = compare_skills(job_skills, res_skills)

    job_report = job_analysis_report(job_skills)
    gap_report = skill_gap_report(matched, missing, score)
    resume_report = resume_suggestions(job_skills, missing)
    questions = interview_questions(job_skills, kb_text)
    create_tracker()
    reminders = generate_reminders()

    final_report = f"""
CareerPrep Job-Hunting Agent Report
Generated: {datetime.now()}

{job_report}
{gap_report}
{resume_report}
{questions}
{reminders}
"""
    save_file(os.path.join(OUTPUT_DIR, "job_analysis_report.txt"), job_report)
    save_file(os.path.join(OUTPUT_DIR, "skill_gap_report.txt"), gap_report)
    save_file(os.path.join(OUTPUT_DIR, "tailored_resume_suggestions.txt"), resume_report)
    save_file(os.path.join(OUTPUT_DIR, "interview_questions.txt"), questions)
    save_file(os.path.join(OUTPUT_DIR, "final_agent_report.txt"), final_report)
    save_file(os.path.join(TRACKER_DIR, "reminders.txt"), reminders)

    print("Agent Completed Successfully ✅")
    print("Match Score:", score)

if __name__ == "__main__":
    run_agent()
