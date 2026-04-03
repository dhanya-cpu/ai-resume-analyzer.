"""
DEMO: AI Resume Analyzer - Command Line Version
For testing without Streamlit
"""

import sys
from pathlib import Path

print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                  🤖 AI RESUME ANALYZER - DEMO VERSION                        ║
║                      Command Line Interface Test                             ║
╚══════════════════════════════════════════════════════════════════════════════╝
""")

# Check if preprocess module exists
try:
    from preprocess import preprocess_resume, extract_skills, extract_education
    print("✅ Preprocessing module loaded successfully!")
except ImportError as e:
    print(f"⚠️ Note: For full functionality, install dependencies with:")
    print(f"   pip install -r requirements.txt")
    print()

# Test with sample resume text
sample_resume_text = """
DHANYA SHARMA
Email: dhanya.sharma@email.com | Phone: +91-XXXXXXXXXX
LinkedIn: linkedin.com/in/dhanyasharma

PROFESSIONAL SUMMARY
Results-driven Machine Learning Engineer with 3+ years of experience in developing 
and deploying AI/ML solutions. Proficient in Python, TensorFlow, PyTorch, and cloud 
technologies. Strong background in data analysis, NLP, and computer vision projects.

TECHNICAL SKILLS
Python, Java, JavaScript, C++, SQL, TensorFlow, PyTorch, Scikit-learn, Pandas, 
NumPy, Docker, Kubernetes, AWS, Azure, Machine Learning, Deep Learning, NLP, 
Data Analysis, REST API, Flask, Django, React, MongoDB, PostgreSQL

PROFESSIONAL EXPERIENCE

Senior Machine Learning Engineer | Tech Company Inc. | Jan 2022 - Present
- Lead ML projects for recommendation systems, improved accuracy by 23%
- Deployed 5+ models to production using Docker and Kubernetes
- Mentored 3 junior engineers in ML best practices
- Reduced inference time by 40% through optimization

ML Engineer | DataX Solutions | Jun 2020 - Dec 2021
- Developed NLP models for sentiment analysis achieving 87% accuracy
- Built data pipeline processing 1M+ records daily
- Implemented CI/CD pipelines using Jenkins and Git

Data Scientist Intern | AI Labs | Jan 2020 - May 2020
- Analyzed customer data and created predictive models
- Built dashboards using Tableau for stakeholder reporting

EDUCATION
B.Tech in Artificial Intelligence and Machine Learning
Institute of Technology, India | 2019
GPA: 3.8/4.0

CERTIFICATIONS
- AWS Certified Solutions Architect - Associate
- TensorFlow Developer Certificate
- Google Cloud Professional ML Engineer
"""

print("\n" + "="*80)
print("DEMO: Resume Analysis")
print("="*80)

# Simple skill extraction demo
print("\n📄 SAMPLE RESUME ANALYSIS:")
print("-" * 80)

technical_skills = {
    'Python', 'Java', 'JavaScript', 'C++', 'Go', 'Rust', 'TypeScript',
    'SQL', 'TensorFlow', 'PyTorch', 'Scikit-learn', 'Pandas', 'NumPy',
    'AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins', 'Git',
    'Machine Learning', 'Deep Learning', 'NLP', 'Data Analysis',
    'REST API', 'Flask', 'Django', 'React', 'MongoDB', 'PostgreSQL'
}

# Extract skills
found_skills = []
for skill in technical_skills:
    if skill.lower() in sample_resume_text.lower():
        found_skills.append(skill)

print(f"\n✅ FORMAT: Text extracted from resume")
print(f"📊 CHARACTERS: {len(sample_resume_text)}")
print(f"🛠️  SKILLS FOUND: {len(found_skills)}")
print("\nTechnical Skills Detected:")
for skill in sorted(set(found_skills)):
    print(f"  • {skill}")

# Education extraction
education_keywords = ['B.Tech', 'M.Tech', 'MBA', 'Master', 'Bachelor', 'PhD']
found_education = []
for keyword in education_keywords:
    if keyword.lower() in sample_resume_text.lower():
        found_education.append(keyword)

print(f"\n🎓 EDUCATION: {len(found_education)}")
for edu in found_education:
    print(f"  • {edu}")

# Experience extraction
import re
years_pattern = r'(\d+)\+?\s*(?:years?|yrs?)'
years_match = re.findall(years_pattern, sample_resume_text, re.IGNORECASE)

print(f"\n📅 EXPERIENCE: {len(years_match)} years identified")
if years_match:
    for year in years_match:
        print(f"  • {year}+ years")

# Job matching demo
print("\n" + "="*80)
print("JOB MATCHING DEMO (Using Keyword Matching)")
print("="*80)

jobs = [
    {
        'title': 'Data Scientist',
        'company': 'Google',
        'required_skills': ['Python', 'Machine Learning', 'SQL', 'TensorFlow']
    },
    {
        'title': 'ML Engineer',
        'company': 'Microsoft',
        'required_skills': ['Python', 'PyTorch', 'Deep Learning', 'Kubernetes']
    },
    {
        'title': 'Python Developer',
        'company': 'Amazon',
        'required_skills': ['Python', 'AWS', 'REST API', 'SQL']
    },
    {
        'title': 'AI Engineer',
        'company': 'Apple',
        'required_skills': ['Python', 'Machine Learning', 'NLP', 'Docker']
    },
    {
        'title': 'Data Engineer',
        'company': 'Uber',
        'required_skills': ['Python', 'SQL', 'Pandas', 'AWS']
    }
]

resume_skills_set = set(found_skills)

print("\n🎯 TOP JOB MATCHES:")
print()

matches_with_scores = []
for job in jobs:
    required = set(job['required_skills'])
    matching = resume_skills_set & required
    score = (len(matching) / len(required) * 100) if required else 0
    
    matches_with_scores.append({
        'title': job['title'],
        'company': job['company'],
        'score': score,
        'matching': matching,
        'required': required
    })

matches_with_scores.sort(key=lambda x: x['score'], reverse=True)

for idx, match in enumerate(matches_with_scores[:5], 1):
    print(f"#{idx}. {match['title']} at {match['company']}")
    print(f"    Match Score: {match['score']:.0f}%")
    print(f"    Matching Skills: {len(match['matching'])} / {len(match['required'])}")
    if len(match['matching']) < len(match['required']):
        missing = match['required'] - match['matching']
        print(f"    Missing Skills: {', '.join(list(missing)[:2])}")
    print()

# Resume score demo
print("="*80)
print("RESUME STRENGTH SCORE CALCULATION")
print("="*80 + "\n")

skills_score = min(len(found_skills) * 5, 30)
education_score = min(len(found_education) * 10, 20)
experience_score = min(len(years_match) * 10, 30) if years_match else 0
content_score = min(len(sample_resume_text) / 100, 20)

total_score = skills_score + education_score + experience_score + content_score

print(f"Skills Score (0-30):        {skills_score:.1f}  ({len(found_skills)} skills × 5)")
print(f"Education Score (0-20):     {education_score:.1f}  ({len(found_education)} qualifications × 10)")
print(f"Experience Score (0-30):    {experience_score:.1f}  ({len(years_match)} years × 10)")
print(f"Content Quality (0-20):     {content_score:.1f}  (length factor)")
print("-" * 50)
print(f"TOTAL RESUME SCORE (0-100): {min(total_score, 100):.1f}")

if total_score >= 75:
    rating = "EXCELLENT"
    emoji = "🟢"
elif total_score >= 50:
    rating = "GOOD"
    emoji = "🟡"
else:
    rating = "NEEDS IMPROVEMENT"
    emoji = "🔴"

print(f"Rating: {emoji} {rating}\n")

# Recommendations
print("="*80)
print("RECOMMENDATIONS")
print("="*80 + "\n")

recommendations = [
    "✅ You have a good number of technical skills - keep them updated",
    "✅ Your experience level is solid - highlight achievements with metrics",
    "💡 Quantify your accomplishments (23% accuracy improvement - good!)",
    "💡 Consider adding more recent projects to maintain relevance",
    "💡 Include certifications prominently (AWS, TensorFlow - great!)",
    "⚠️  Focus on deep learning and NLP skills for top tech companies",
    "🎯 Top recommended roles: Data Scientist, ML Engineer, AI Engineer"
]

for rec in recommendations:
    print(rec)

print("\n" + "="*80)
print("INSTALLATION & FULL FEATURES")
print("="*80 + "\n")

print("""
This is the DEMO version showing the pipeline concept.

For FULL FEATURES including:
✓ Interactive Streamlit web interface
✓ PDF/DOCX resume parsing
✓ AI-powered embeddings & similarity matching
✓ Beautiful visualizations (charts, gauges)
✓ Export results as PDF/CSV
✓ Company recommendations
✓ Career path analysis

RUN THESE COMMANDS:

1. Activate virtual environment:
   venv\\Scripts\\activate.bat

2. Install dependencies:
   pip install -r requirements.txt

3. Generate sample resume:
   python generate_sample_resume.py

4. Start the web app:
   streamlit run main.py

The app will open at: http://localhost:8501

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⏱️ First run takes 2-3 minutes (downloading AI model)
⚡ Subsequent runs are instant (<5 seconds)

📊 System capabilities:
   • Analyzes 20+ different job roles
   • Calculates skill gaps automatically
   • Generates personalized feedback
   • Recommends target companies
   • Exports professional reports

Questions? Check SETUP.md or README.md

🚀 Ready to get started? Run 'streamlit run main.py'
""")

print("="*80)
print("Demo completed! Install full version for complete features.")
print("="*80)
