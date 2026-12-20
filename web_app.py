from flask import Flask, render_template, request, send_file
from PyPDF2 import PdfReader
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        resume = request.files["resume"]

        if resume and resume.filename.endswith(".pdf"):
            pdf_reader = PdfReader(resume)
            resume_text = ""

            for page in pdf_reader.pages:
                resume_text += page.extract_text() or ""

            print("Resume text extracted successfully!")
        else:
            print("Please upload a PDF resume.")
        name = request.form["candidate_name"]
        email = request.form["email"]
        phone = request.form["phone"]
        qualification = request.form["qualification"]
        skills = resume_text.lower()
        experience = float(request.form["experience"])
        job_role = request.form["job_role"]
        job_description = request.form["job_description"].lower()
        required_experience = float(request.form["required_experience"])
        skill_list = ["python", "java", "sql", "html", "css", "javascript"]
        required_skills = [
            skill for skill in skill_list
            if skill in job_description
        ]

        candidate_skills = [
            skill for skill in skill_list
            if skill in skills
        ]

        matched_skills = [
            skill for skill in required_skills
            if skill in candidate_skills
        ]

        if required_skills:
            match_percentage = (
                len(matched_skills) / len(required_skills)
            ) * 100
        else:
            match_percentage = 0

        missing_skills = [
            skill for skill in required_skills
            if skill not in candidate_skills
        ]

        if experience >= required_experience:
            experience_status = "Eligible"
        else:
            experience_status = "Not Eligible"

        if match_percentage >= 60 and experience >= required_experience:
            final_result = "Candidate Selected"
        else:
            final_result = "Candidate Not Selected"

        result = {
            "name": name,
            "email": email,
            "phone": phone,
            "qualification": qualification,
            "skills": skills,
            "resume_text": resume_text,
            "job_role": job_role,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "match_percentage": round(match_percentage, 2),
            "experience_status": experience_status,
            "final_result": final_result,
            "resume_text": resume_text
        }
        with open("candidate_report.txt", "w", encoding="utf-8") as file:
            file.write("AI RESUME SCREENING REPORT\n")
            file.write(f"Candidate Name: {result['name']}\n")
            file.write(f"Email: {result['email']}\n")
            file.write(f"Job Role: {result['job_role']}\n")
            file.write(f"Resume Text: {result['resume_text']}\n")
            file.write(f"Matched Skills: {result['matched_skills']}\n")
            file.write(f"Missing Skills: {result['missing_skills']}\n")
            file.write(f"Match Percentage: {result['match_percentage']}%\n")
            file.write(f"Experience Status: {result['experience_status']}\n")
            file.write(f"Final Result: {result['final_result']}\n")

    return render_template("index.html", result=result)

@app.route("/download")
def download_report():
    return send_file("candidate_report.txt", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
    