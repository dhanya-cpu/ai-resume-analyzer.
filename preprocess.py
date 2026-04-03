"""
Resume Preprocessing Module
- Extract text from PDF/DOCX
- Clean and normalize text
- Extract key sections (skills, education, experience)
"""

import re
import PyPDF2
from pathlib import Path
import string

def extract_text_from_pdf(pdf_path):
    """Extract text from PDF file."""
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
        return text
    except Exception as e:
        print(f"Error extracting PDF: {e}")
        return None

def extract_text_from_docx(docx_path):
    """Extract text from DOCX file."""
    try:
        from docx import Document
        doc = Document(docx_path)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text
    except Exception as e:
        print(f"Error extracting DOCX: {e}")
        return None

def extract_resume_text(file_path):
    """Extract text from PDF or DOCX."""
    file_path = Path(file_path)
    
    if file_path.suffix.lower() == '.pdf':
        return extract_text_from_pdf(file_path)
    elif file_path.suffix.lower() == '.docx':
        return extract_text_from_docx(file_path)
    else:
        return None

def clean_text(text):
    """Clean and normalize text."""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    # Remove special characters but keep basic punctuation
    text = re.sub(r'[^\w\s\-\.\,\(\)\:]', '', text)
    return text.strip()

def extract_skills(text):
    """Extract skills from resume text."""
    # Common technical skills
    technical_skills = {
        'Python', 'Java', 'JavaScript', 'C++', 'C#', 'Go', 'Rust', 'TypeScript',
        'SQL', 'HTML', 'CSS', 'React', 'Angular', 'Vue', 'Flask', 'Django',
        'TensorFlow', 'PyTorch', 'Scikit-learn', 'Pandas', 'NumPy', 'Keras',
        'AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins', 'Git',
        'Machine Learning', 'Deep Learning', 'NLP', 'Computer Vision',
        'Data Analysis', 'Data Science', 'ETL', 'Tableau', 'Power BI',
        'MongoDB', 'PostgreSQL', 'MySQL', 'Redis', 'Elasticsearch',
        'Linux', 'Windows', 'REST API', 'GraphQL', 'Microservices',
        'System Design', 'Agile', 'Scrum', 'DevOps', 'CI/CD'
    }
    
    found_skills = []
    text_words = text.split()
    
    for skill in technical_skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)
    
    return list(set(found_skills))  # Remove duplicates

def extract_education(text):
    """Extract education information."""
    education_keywords = ['B.Tech', 'B.S', 'M.Tech', 'M.S', 'MBA', 'Bachelor', 
                         'Master', 'PhD', 'BTech', 'MTech', 'BSc', 'MSc']
    
    found_education = []
    for keyword in education_keywords:
        if keyword.lower() in text.lower():
            found_education.append(keyword)
    
    return list(set(found_education))

def extract_experience(text):
    """Extract experience (years and job titles)."""
    # Extract years of experience
    years_pattern = r'(\d+)\+?\s*(?:years?|yrs?)'
    years_match = re.findall(years_pattern, text, re.IGNORECASE)
    
    # Extract job titles
    job_titles = ['Engineer', 'Developer', 'Analyst', 'Manager', 'Lead', 
                  'Architect', 'Scientist', 'Specialist', 'Consultant',
                  'Intern', 'Associate', 'Senior', 'Junior', 'Executive']
    
    found_titles = []
    for title in job_titles:
        if title.lower() in text.lower():
            found_titles.append(title)
    
    return {
        'years_of_experience': years_match,
        'job_titles': list(set(found_titles))
    }

def preprocess_resume(file_path):
    """Complete preprocessing pipeline."""
    # Extract text
    raw_text = extract_resume_text(file_path)
    
    if not raw_text:
        return None
    
    # Clean text
    cleaned_text = clean_text(raw_text)
    
    # Extract components
    skills = extract_skills(cleaned_text)
    education = extract_education(cleaned_text)
    experience = extract_experience(cleaned_text)
    
    return {
        'raw_text': raw_text,
        'cleaned_text': cleaned_text,
        'skills': skills,
        'education': education,
        'experience': experience
    }
