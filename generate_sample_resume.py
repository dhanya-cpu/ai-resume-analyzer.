"""
Sample Resume Generator
Generates test resume files in DOCX format for testing the analyzer
"""

from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pathlib import Path

def create_sample_resume_docx():
    """Create a sample resume in DOCX format."""
    
    doc = Document()
    
    # Title
    title = doc.add_paragraph()
    title_run = title.add_run("DHANYA SHARMA")
    title_run.font.size = Pt(16)
    title_run.bold = True
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Contact info
    contact = doc.add_paragraph()
    contact_text = contact.add_run("Email: dhanya.sharma@email.com | Phone: +91-XXXXXXXXXX | LinkedIn: linkedin.com/in/dhanyasharma")
    contact_text.font.size = Pt(10)
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Sections
    sections = {
        "PROFESSIONAL SUMMARY": 
            "Results-driven Machine Learning Engineer with 3+ years of experience in developing and deploying AI/ML solutions. "
            "Proficient in Python, TensorFlow, PyTorch, and cloud technologies. Strong background in data analysis, NLP, and computer vision projects.",
        
        "TECHNICAL SKILLS":
            "Python | Java | JavaScript | C++ | SQL | TensorFlow | PyTorch | Scikit-learn | Pandas | NumPy | "
            "Docker | Kubernetes | AWS | Azure | Machine Learning | Deep Learning | NLP | Data Analysis | "
            "REST API | Flask | Django | React | MongoDB | PostgreSQL | Git | Agile",
        
        "PROFESSIONAL EXPERIENCE":
            "Senior Machine Learning Engineer | Tech Company Inc. | Jan 2022 - Present\n"
            "• Lead ML projects for recommendation systems, improved accuracy by 23%\n"
            "• Deployed 5+ models to production using Docker and Kubernetes\n"
            "• Mentored 3 junior engineers in ML best practices\n\n"
            "ML Engineer | DataX Solutions | Jun 2020 - Dec 2021\n"
            "• Developed NLP models for sentiment analysis achieving 87% accuracy\n"
            "• Built data pipeline processing 1M+ records daily\n"
            "• Implemented CI/CD pipelines using Jenkins and Git\n\n"
            "Data Scientist Intern | AI Labs | Jan 2020 - May 2020\n"
            "• Analyzed customer data and created predictive models\n"
            "• Built dashboards using Tableau for stakeholder reporting",
        
        "EDUCATION":
            "B.Tech in Artificial Intelligence and Machine Learning\n"
            "Institute of Technology, India | 2019\n"
            "GPA: 3.8/4.0",
        
        "CERTIFICATIONS":
            "AWS Certified Solutions Architect - Associate | "
            "TensorFlow Developer Certificate | "
            "Google Cloud Professional ML Engineer",
        
        "PROJECTS":
            "Smart Resume Analyzer: Built GenAI system for resume parsing with Sentence Transformers\n"
            "Image Classification: Developed CNN model achieving 91% accuracy on medical images\n"
            "Data Pipeline: Created ETL pipeline processing 1M+ records daily",
    }
    
    for section_title, section_content in sections.items():
        # Section heading
        heading = doc.add_heading(section_title, level=1)
        heading.style = 'Heading 1'
        
        # Section content
        para = doc.add_paragraph(section_content)
        para.style = 'Normal'
    
    # Save file
    output_path = Path("sample_resume.docx")
    doc.save(output_path)
    print(f"✅ Sample resume created: {output_path}")
    return output_path

if __name__ == "__main__":
    create_sample_resume_docx()
    print("Sample resume is ready for testing!")
