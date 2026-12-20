import re

# AI Resume Screening System

print("Welcome to AI Resume Screening System!")
print("Our project is starting.")

name = input("Enter your name: ")
print("Welcome", name)

email = input("Enter your email address: ")
print("Your email is:", email)

phone = input("Enter your phone number: ")
print("Your phone number is:", phone)

qualification = input("Enter your qualification: ")
print("Your qualification is:", qualification)

skills = input("Enter your skills: ")
print("Your skills are:", skills)

experience = input("Enter your experience (in years): ")
print("Your experience is:", experience, "years")

# Job Details

job_role = input("Enter the job role: ")
print("Job role:", job_role)

required_skills_input = input("Enter the required skills for this job: ")
print("Required job skills:", required_skills_input)

required_experience = input("Enter the required experience (in years): ")
print("Required experience:", required_experience, "years")

print("\n========== JOB DETAILS ==========")
print("Job Role:", job_role)
print("Required Skills:", required_skills_input)
print("Required Experience:", required_experience, "years")
print("=================================")

print("\n========== CANDIDATE DETAILS ==========")
print("Name:", name)
print("Email:", email)
print("Phone:", phone)
print("Qualification:", qualification)
print("Skills:", skills)
print("Experience:", experience, "years")
print("======================================")

job_description = input("Enter the job description: ")
print("Job Description:", job_description)

candidate_skills = skills.lower().split(",")

required_skills = [skill.strip() for skill in required_skills_input.lower().split(",")]

matched_skills = []

for skill in candidate_skills:
    if skill.strip() in required_skills:
        matched_skills.append(skill.strip())

print("\nMatched Skills:", matched_skills)
print("Number of Matched Skills:", len(matched_skills)) 

total_required_skills = len(required_skills)
match_percentage = (len(matched_skills) / total_required_skills) * 100

print("Skill Match Percentage:", match_percentage, "%")

if float(experience) >= float(required_experience):
    print("Experience Status: Eligible")
else:
    print("Experience Status: Not Eligible")

if match_percentage >= 60 and float(experience) >= float(required_experience):
    print("Final Result: Candidate Selected")
else:
    print("Final Result: Candidate Not Selected")

missing_skills = []

for skill in required_skills:
    if skill not in candidate_skills:
        missing_skills.append(skill)

print("Missing Skills:", missing_skills)

# Save Screening Report

with open("candidate_report.txt", "w") as file:
    file.write("AI RESUME SCREENING REPORT\n")
    file.write("==========================\n")
    file.write(f"Candidate Name: {name}\n")
    file.write(f"Email: {email}\n")
    file.write(f"Phone: {phone}\n")
    file.write(f"Qualification: {qualification}\n")
    file.write(f"Skills: {skills}\n")
    file.write(f"Experience: {experience} years\n")
    file.write(f"Job Role: {job_role}\n")
    file.write(f"Matched Skills: {matched_skills}\n")
    file.write(f"Missing Skills: {missing_skills}\n")
    file.write(f"Skill Match Percentage: {match_percentage:.2f}%\n")
    file.write("Final Result: Candidate Selected\n")

print("\nScreening report saved successfully!")