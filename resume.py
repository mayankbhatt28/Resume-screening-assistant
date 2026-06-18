print("=" * 50)
print("AI RESUME SCREENING ASSISTANT")
print("=" * 50)

resume = input("\nPaste Resume Text:\n\n").lower()

score = 0

skills = {
    "python": 15,
    "java": 10,
    "sql": 10,
    "machine learning": 20,
    "communication": 10,
    "teamwork": 10,
    "problem solving": 10,
    "excel": 5,
    "power bi": 5,
    "data analysis": 5
}

matched_skills = []
missing_skills = []

# Skill Analysis
for skill, points in skills.items():
    if skill in resume:
        score += points
        matched_skills.append(skill.title())
    else:
        missing_skills.append(skill.title())

# Education Check
education = "Not Mentioned"

if "mca" in resume:
    education = "MCA"
    score += 10
elif "btech" in resume:
    education = "B.Tech"
    score += 10
elif "bca" in resume:
    education = "BCA"
    score += 5

# Experience Check
experience = "Fresher"

if "internship" in resume:
    experience = "Internship Experience"
    score += 5

if "project" in resume:
    score += 5

# Maximum score limit
if score > 100:
    score = 100

# Candidate Level
if score >= 80:
    level = "Advanced"
elif score >= 50:
    level = "Intermediate"
else:
    level = "Beginner"

# Hiring Decision
if score >= 75:
    decision = "Highly Recommended"
elif score >= 60:
    decision = "Shortlisted"
elif score >= 40:
    decision = "Consider for Interview"
else:
    decision = "Not Shortlisted"

# Report
print("\n" + "=" * 50)
print("RESUME ANALYSIS REPORT")
print("=" * 50)

print("\nSkills Found:")
for skill in matched_skills:
    print("✓", skill)

print("\nMissing Skills:")
for skill in missing_skills:
    print("✗", skill)

print("\nEducation :", education)
print("Experience:", experience)
print("Level     :", level)

print(f"\nResume Score: {score}/100")
print("Decision    :", decision)

print("\nRecommendations:")
if missing_skills:
    print("Improve these skills:")
    for skill in missing_skills:
        print("-", skill)
else:
    print("Excellent! All required skills were found.")

print("\n" + "=" * 50)
print("Screening Completed Successfully!")
print("=" * 50)