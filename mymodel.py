"""
AI Model Module
- Generate embeddings for resume and job descriptions
- Calculate similarity scores
- Suggest role matches
- Perform skill gap analysis
- Generate LLM-based feedback
"""

import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import json

class ResumeAnalyzer:
    """Main AI model for resume analysis."""
    
    def __init__(self):
        """Initialize the analyzer with pre-trained model."""
        print("Loading Sentence Transformer model...")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')  # Lightweight model
        print("Model loaded successfully!")
        
    def generate_embedding(self, text):
        """Generate embedding vector for text."""
        if not text or len(text.strip()) == 0:
            return np.zeros(self.model.get_sentence_embedding_dimension())
        return self.model.encode(text)
    
    def calculate_similarity(self, resume_embedding, job_embedding):
        """Calculate cosine similarity between resume and job."""
        similarity = cosine_similarity([resume_embedding], [job_embedding])[0][0]
        return round(similarity * 100, 2)  # Convert to percentage
    
    def match_jobs(self, resume_data, job_descriptions):
        """Match resume with job descriptions and score them."""
        # Generate resume embedding
        resume_text = resume_data.get('cleaned_text', '')
        resume_embedding = self.generate_embedding(resume_text)
        
        matches = []
        for idx, job in job_descriptions.iterrows():
            job_text = f"{job['job_title']} {job['description']} {job['required_skills']}"
            job_embedding = self.generate_embedding(job_text)
            
            similarity_score = self.calculate_similarity(resume_embedding, job_embedding)
            
            matches.append({
                'job_title': job['job_title'],
                'company': job['company'],
                'match_score': similarity_score,
                'required_skills': job['required_skills'],
                'job_id': idx
            })
        
        # Sort by match score
        matches = sorted(matches, key=lambda x: x['match_score'], reverse=True)
        return matches
    
    def identify_skill_gaps(self, resume_skills, job_required_skills):
        """Identify missing skills between resume and job."""
        required_set = set(skill.lower() for skill in job_required_skills.split(','))
        resume_set = set(skill.lower().strip() for skill in resume_skills)
        
        missing_skills = required_set - resume_set
        matching_skills = required_set & resume_set
        
        return {
            'missing_skills': list(missing_skills),
            'matching_skills': list(matching_skills),
            'coverage': round((len(matching_skills) / len(required_set) * 100), 2) if required_set else 0
        }
    
    def analyze_resume_score(self, resume_data, job_descriptions):
        """Calculate overall resume strength score."""
        skills_count = len(resume_data.get('skills', []))
        education_count = len(resume_data.get('education', []))
        experience_data = resume_data.get('experience', {})
        years = len(experience_data.get('years_of_experience', []))
        titles = len(experience_data.get('job_titles', []))
        
        # Calculate score (out of 100)
        skills_score = min(skills_count * 5, 30)  # Max 30 points
        education_score = min(education_count * 10, 20)  # Max 20 points
        experience_score = min((years + titles) * 5, 30)  # Max 30 points
        content_quality = min(len(resume_data.get('cleaned_text', '')) / 100, 20)  # Max 20 points
        
        total_score = skills_score + education_score + experience_score + content_quality
        
        return {
            'overall_score': round(min(total_score, 100), 2),
            'skills_score': round(skills_score, 2),
            'education_score': round(education_score, 2),
            'experience_score': round(experience_score, 2),
            'content_quality_score': round(content_quality, 2)
        }
    
    def generate_llm_feedback(self, resume_data, top_match):
        """Generate AI-based feedback on resume (using rule-based approach)."""
        feedback = []
        
        # Check skills
        if len(resume_data['skills']) < 5:
            feedback.append("❌ Add more technical skills to your resume. Aim for at least 5-8 key skills.")
        else:
            feedback.append("✅ Good number of technical skills listed.")
        
        # Check education
        if len(resume_data['education']) == 0:
            feedback.append("⚠️ Consider adding your educational background (degree, institution, year).")
        else:
            feedback.append("✅ Education section is present.")
        
        # Check experience
        years = resume_data['experience'].get('years_of_experience', [])
        if len(years) == 0:
            feedback.append("⚠️ Quantify your experience - mention years of work experience.")
        
        # Check text length
        text_length = len(resume_data['cleaned_text'])
        if text_length < 500:
            feedback.append("⚠️ Your resume seems brief. Add more details about achievements and projects.")
        else:
            feedback.append("✅ Resume has sufficient detail.")
        
        # Tips based on top match
        if top_match:
            missing_skills = set(top_match['required_skills'].split(',')) - set(resume_data['skills'])
            if missing_skills:
                feedback.append(f"💡 Study these missing skills for '{top_match['job_title']}': {', '.join(list(missing_skills)[:3])}")
        
        # Generic improvements
        feedback.append("💡 Use quantified achievements (e.g., 'Improved performance by 20%' instead of 'Improved performance')")
        feedback.append("💡 Add notable projects and their impact")
        feedback.append("💡 Include certifications and achievements")
        
        return feedback
    
    def suggest_companies(self, resume_data, job_descriptions):
        """Suggest companies based on resume strengths."""
        skills = resume_data.get('skills', [])
        
        suggested_companies = []
        
        for idx, job in job_descriptions.iterrows():
            job_skills = set(job['required_skills'].split(','))
            resume_skills = set(skills)
            skill_match = len(job_skills & resume_skills) / len(job_skills) if job_skills else 0
            
            if skill_match > 0.5:  # More than 50% skill match
                suggested_companies.append({
                    'company': job['company'],
                    'job_title': job['job_title'],
                    'skill_match': round(skill_match * 100, 2)
                })
        
        # Remove duplicates and sort
        unique_companies = {}
        for item in suggested_companies:
            key = item['company']
            if key not in unique_companies or item['skill_match'] > unique_companies[key]['skill_match']:
                unique_companies[key] = item
        
        return sorted(unique_companies.values(), key=lambda x: x['skill_match'], reverse=True)[:5]
