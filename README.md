# 🤖 AI Resume Analyzer

> **GenAI-Powered System to Analyze Resumes, Identify Skill Gaps, and Suggest Career Opportunities**

[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 🎯 Project Overview

AI Resume Analyzer is a GenAI-based system that helps users:
- 📄 **Upload and parse resumes** (PDF/DOCX)
- 🔍 **Extract and analyze** resume content
- 💼 **Match with relevant job roles** using AI embeddings
- 🏢 **Suggest target companies** based on skill alignment
- 🎓 **Identify skill gaps** for career growth
- 💡 **Get AI-powered resume feedback** and improvement suggestions
- 📊 **Visualize career analytics** and insights

## 🏗️ System Architecture

```
┌─────────────────┐
│  User Resume    │
│  (PDF/DOCX)     │
└────────┬────────┘
         │
    ┌────▼──────────────────┐
    │  Text Extraction      │
    │  (PyPDF2/python-docx) │
    └────┬───────────────────┘
         │
    ┌────▼──────────────┐
    │  Preprocessing    │
    │  • Clean text     │
    │  • Extract skills │
    │  • Extract edu    │
    └────┬──────────────┘
         │
    ┌────▼──────────────────────┐
    │  Vector Embedding         │
    │  (Sentence-Transformers)  │
    └────┬───────────────────────┘
         │
    ┌────▼─────────────────────────┐
    │  Similarity Analysis          │
    │  • Job matching               │
    │  • Company suggestions        │
    │  • Skill gap detection        │
    └────┬──────────────────────────┘
         │
    ┌────▼──────────────────────┐
    │  Output & Visualization   │
    │  • Resume score           │
    │  • Top matches            │
    │  • Recommendations        │
    └───────────────────────────┘
```

## 📦 Project Structure

```
ai_resume_ananalyzer/
│
├── main.py                 # Streamlit UI & orchestrator
├── mymodel.py              # AI analysis engine
├── preprocess.py           # Resume parsing & preprocessing
├── requirements.txt        # Python dependencies
├── dataset_sample.csv      # Sample job descriptions
├── README.md               # Documentation
└── results_output.txt      # Analysis results
```

## 🛠️ Technology Stack

### Core Technologies
- **Python 3.8+** - Primary language
- **Streamlit** - Interactive web UI
- **PyPDF2** - PDF text extraction
- **python-docx** - DOCX parsing

### AI/ML Stack
- **Sentence-Transformers** - Pre-trained embeddings
- **scikit-learn** - Similarity calculations
- **Pandas** - Data manipulation
- **NumPy** - Numerical operations

### Visualization
- **Plotly** - Interactive charts
- **Matplotlib** - Static plots

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to project directory**
```bash
cd ai_resume_ananalyzer
```

2. **Create virtual environment** (optional but recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Running the Application

```bash
streamlit run main.py
```

The application will open at `http://localhost:8501`

## 📖 Usage Guide

### Step 1: Upload Resume
- Click the file uploader in the sidebar
- Select your resume (PDF or DOCX format)
- Maximum file size: 50MB

### Step 2: View Analysis
The application provides 5 main tabs:

#### 📊 Summary Tab
- **Resume Strength Score** (0-100)
- Extracted skills, education, and experience
- Score breakdown by category

#### 💼 Job Matches Tab
- Top 5 recommended job roles
- Match percentage for each role
- Required skills analysis

#### 🎯 Skill Gap Tab
- Skills you have vs. required skills
- Missing skills to develop
- Skill coverage percentage

#### 💡 Feedback Tab
- AI-powered resume improvement suggestions
- Action items for career growth
- Best practices and tips

#### 📈 Analytics Tab
- Top 5 company recommendations
- Company-wise skill match visualization
- Skill distribution by category

### Step 3: Download Results
- Export analysis report as TXT
- Download job matches as CSV

## 🔧 Technical Details

### Core Functions

#### `preprocess.py`
- `extract_text_from_pdf()` - Extract text from PDF
- `extract_text_from_docx()` - Extract text from DOCX
- `clean_text()` - Normalize and clean resume text
- `extract_skills()` - Identify technical skills
- `extract_education()` - Find education details
- `extract_experience()` - Parse work experience
- `preprocess_resume()` - Complete pipeline

#### `mymodel.py`
- `ResumeAnalyzer` - Main AI class
- `generate_embedding()` - Create vector embeddings
- `calculate_similarity()` - Compute cosine similarity
- `match_jobs()` - Find matching job roles
- `identify_skill_gaps()` - Analyze missing skills
- `analyze_resume_score()` - Calculate resume strength
- `generate_llm_feedback()` - Generate suggestions
- `suggest_companies()` - Recommend target companies

#### `main.py`
- Streamlit UI components
- Data visualization
- Results export functionality
- Pipeline orchestration

### Embedding Model
- **Model**: `all-MiniLM-L6-v2` (from sentence-transformers)
- **Dimensions**: 384-dimensional vectors
- **Performance**: Lightweight and fast (~150MB)
- **Accuracy**: Good balance between speed and quality

### Similarity Scoring
- **Method**: Cosine Similarity
- **Range**: 0-100%
- **Formula**: cos(A, B) = (A·B) / (||A|| × ||B||)

## 📊 Dataset

The `dataset_sample.csv` contains:
- 20 real-world job roles
- Companies: Google, Microsoft, Amazon, TCS, Flipkart, etc.
- Job descriptions and required skills
- Expandable to your own job database

## 💡 Features

### ✅ Core Features
- Resume parsing (PDF/DOCX)
- Skill extraction
- Job role matching
- Skill gap analysis
- Resume scoring
- AI feedback generation
- Company recommendations

### 🎯 Analytics Features
- Resume strength visualization
- Match score comparisons
- Skill distribution charts
- Company recommendations
- Career insights

### 📥 Export Options
- TXT report download
- CSV match export
- JSON results (can be added)

## 🔍 How It Works

### Pipeline Flow

1. **Upload** → User uploads resume (PDF/DOCX)

2. **Extract** → Convert document to text
   - PDF: PyPDF2
   - DOCX: python-docx

3. **Preprocess** → Clean and structure data
   - Remove special characters
   - Extract sections (skills, education, experience)
   - Normalize text

4. **Embed** → Convert to vectors
   - Resume text → 384-dim vector
   - All job descriptions → vectors
   - Company data → vectors

5. **Analyze** → Compare and match
   - Cosine similarity scoring
   - Sort matches by score
   - Calculate skill gaps

6. **Output** → Generate insights
   - Resume score (0-100)
   - Job matches with scores
   - Missing skills
   - AI recommendations
   - Company suggestions

## 🎓 Career Insights Generated

### Resume Score Components
- **Skills** (0-30 pts) - Number of technical skills
- **Education** (0-20 pts) - Educational qualifications
- **Experience** (0-30 pts) - Years and roles
- **Content** (0-20 pts) - Resume comprehensiveness

### Job Match Score
- Based on resume-to-job description similarity
- Considers skill alignment
- Normalized to 0-100%

### Skill Gaps
- Missing technical skills
- Priority levels
- Learning resources (can be added)

## 📈 Extra Features Included

✅ Job role prediction with visualization  
✅ Resume score (out of 100) with breakdown  
✅ Company recommendations with skill matching  
✅ Auto resume feedback based on top match  
✅ Career analytics dashboard  
✅ Interactive charts and visualizations  

## 🚀 Deployment

### Local Deployment
```bash
streamlit run main.py
```

### Cloud Deployment
Deploy to **Streamlit Cloud** (free):
1. Push code to GitHub
2. Connect to Streamlit Cloud
3. Deploy in 1 click

## ⚙️ Configuration

### Modify Job Dataset
Edit `dataset_sample.csv` to add:
- More job roles
- Your target companies
- Required skills

### Customize Skills Dictionary
Edit the `technical_skills` set in `preprocess.py` to include more skills.

### Adjust Score Weights
Modify score weights in `analyze_resume_score()` function.

## 📋 Requirements

See `requirements.txt` for all dependencies:
```
streamlit==1.28.1
sentence-transformers==2.2.2
scikit-learn==1.3.2
pandas==2.0.3
numpy==1.24.3
PyPDF2==3.0.1
python-docx==0.8.11
torch==2.0.1
transformers==4.33.2
plotly==5.16.1
```

## 🐛 Troubleshooting

### PDF extraction fails
- Ensure PDF is not encrypted
- Try converting to text-based PDF

### Model loading takes time
- First run downloads embedding model (~150MB)
- Subsequent runs are faster (cached)

### No skills extracted
- Resume must contain recognizable keywords
- Add more skill keywords to dictionary

### Memory issues
- Run on machine with at least 2GB RAM
- Consider lightweight model alternatives

## 📝 Example Output

```
=== RESUME ANALYSIS ===
Overall Score: 78/100
Skills Found: 12
Education: 2
Experience: 3 years

Top Matches:
1. Data Scientist at Google - 85% match
2. ML Engineer at Microsoft - 78% match
3. Python Developer at Amazon - 72% match

Missing Skills for Top Role:
- Deep Learning
- Docker
- System Design

Recommendations:
- Add more quantified achievements
- Include project descriptions
- Highlight certifications
```

## 🎯 Next Steps & Improvements

- [ ] Integration with LinkedIn API
- [ ] Auto resume rewriting with GPT
- [ ] Interview preparation questions
- [ ] Salary prediction based on skills
- [ ] Real-time job market data
- [ ] Multi-language support
- [ ] Mobile app version
- [ ] Integration with job boards (LinkedIn, Indeed)

## 📚 Learning Resources

- [Sentence Transformers Docs](https://www.sbert.net/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Scikit-learn Similarity](https://scikit-learn.org/stable/modules/metrics.html#cosine-similarity)

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👤 Author

Created as an educational GenAI project demonstrating:
- NLP with pre-trained models
- Vector embeddings and similarity
- Real-world pipeline design
- Streamlit web application development

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Add more job roles and companies
- Improve skill extraction
- Add more visualization options
- Performance optimization

## 📞 Support

For issues or questions:
1. Check troubleshooting section
2. Review code comments
3. Check dataset format

---

**🚀 Build Amazing Careers with AI!**

*Transform your resume into opportunities.*
"# ai-resume-analyzer." 
