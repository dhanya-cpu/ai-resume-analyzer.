SYSTEM ARCHITECTURE - AI Resume Analyzer
=========================================

PIPELINE DIAGRAM:

┌─────────────────────────────────────────────────────────────────────┐
│                     AI RESUME ANALYZER SYSTEM                        │
└─────────────────────────────────────────────────────────────────────┘

LAYER 1: DATA INGESTION
┌─────────────────────────────────────────────────────────────────────┐
│                                                                       │
│   ┌──────────────┐      ┌──────────────┐      ┌──────────────┐     │
│   │   PDF File   │      │  DOCX File   │      │  Text File   │     │
│   └──────┬───────┘      └──────┬───────┘      └──────┬───────┘     │
│          │                      │                      │              │
└──────────┼──────────────────────┼──────────────────────┼──────────────┘
           │                      │                      │
           └──────────────────────┼──────────────────────┘
                                  │
LAYER 2: TEXT EXTRACTION
┌─────────────────────────────────────────────────────────────────────┐
│                                                                      │
│         ┌─────────────────────────────────────────┐                 │
│         │     extract_text_from_pdf()            │                 │
│         │     extract_text_from_docx()           │                 │
│         │     (PyPDF2, python-docx)              │                 │
│         └──────────────────┬──────────────────────┘                 │
│                            │                                         │
│                    Raw Text Output                                  │
│                                                                       │
└────────────────────────────────┬──────────────────────────────────────┘
                                 │
LAYER 3: PREPROCESSING
┌─────────────────────────────────────────────────────────────────────┐
│                                                                       │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │  clean_text()                                                 │  │
│  │  - Remove special characters                                  │  │
│  │  - Normalize whitespace                                       │  │
│  │  - Lowercase                                                  │  │
│  └──────────────────────┬───────────────────────────────────────┘  │
│                         │                                            │
│  ┌──────────────────────▼───────────────────────────────────────┐  │
│  │  extract_skills()     extract_education()  extract_exp()     │  │
│  │  - NLP regex          - Degree detection   - Job titles      │  │
│  │  - Skill keywords     - Institution info   - Years           │  │
│  └──────────────────────┬───────────────────────────────────────┘  │
│                         │                                            │
│               Structured Resume Data                                │
│  {skills, education, experience, cleaned_text}                      │
│                                                                       │
└────────────────────────────────┬──────────────────────────────────────┘
                                 │
LAYER 4: VECTORIZATION/EMBEDDING
┌─────────────────────────────────────────────────────────────────────┐
│                                                                       │
│   ┌──────────────────────────────────────────────────────────────┐  │
│   │   Sentence-Transformers (all-MiniLM-L6-v2)                  │  │
│   │   - Pre-trained model (384-dimensional embeddings)          │  │
│   │   - Resume text → Vector                                    │  │
│   │   - Job description → Vector                                │  │
│   └──────────────────────┬───────────────────────────────────────┘  │
│                          │                                           │
│          Resume Embedding (384-dim)                                 │
│          Job Embeddings (384-dim each)                              │
│                                                                       │
└────────────────────────────────┬──────────────────────────────────────┘
                                 │
LAYER 5: SIMILARITY & ANALYSIS
┌─────────────────────────────────────────────────────────────────────┐
│                                                                       │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │  match_jobs()                                                │  │
│  │  - Cosine similarity calculation                             │  │
│  │  - Resume vs each job description                            │  │
│  │  - Sort by match score (0-100%)                              │  │
│  └──────────┬──────────────────────────────────────────────────┘  │
│             │                                                       │
│  ┌──────────▼──────────────────────────────────────────────────┐  │
│  │  identify_skill_gaps()                                       │  │
│  │  - Required skills vs Resume skills                          │  │
│  │  - Missing skills identification                             │  │
│  │  - Skill coverage percentage                                 │  │
│  └──────────┬──────────────────────────────────────────────────┘  │
│             │                                                       │
│  ┌──────────▼──────────────────────────────────────────────────┐  │
│  │  analyze_resume_score()                                      │  │
│  │  - Skills score (0-30)                                       │  │
│  │  - Education score (0-20)                                    │  │
│  │  - Experience score (0-30)                                   │  │
│  │  - Content quality (0-20)                                    │  │
│  │  - Total: 0-100                                              │  │
│  └──────────┬──────────────────────────────────────────────────┘  │
│             │                                                       │
│  ┌──────────▼──────────────────────────────────────────────────┐  │
│  │  generate_llm_feedback()                                     │  │
│  │  - Rule-based feedback generation                            │  │
│  │  - Resume improvement tips                                   │  │
│  └──────────┬──────────────────────────────────────────────────┘  │
│             │                                                       │
│  ┌──────────▼──────────────────────────────────────────────────┐  │
│  │  suggest_companies()                                         │  │
│  │  - Company-skill matching                                    │  │
│  │  - Top 5 company recommendations                             │  │
│  └──────────┬──────────────────────────────────────────────────┘  │
│             │                                                       │
└─────────────┼───────────────────────────────────────────────────────┘
              │
LAYER 6: OUTPUT & VISUALIZATION
┌─────────────────────────────────────────────────────────────────────┐
│                                                                       │
│   ┌──────────────┐  ┌──────────────┐  ┌──────────────┐             │
│   │  Summary Tab │  │  Job Matches │  │  Skill Gap   │             │
│   │  • Score     │  │  • Top roles │  │  • Missing   │             │
│   │  • Skills    │  │  • Company   │  │  • Coverage  │             │
│   └──────────────┘  └──────────────┘  └──────────────┘             │
│                                                                       │
│   ┌──────────────┐  ┌──────────────┐                               │
│   │  Feedback    │  │  Analytics   │                               │
│   │  • Tips      │  │  • Categories│                               │
│   │  • TODO      │  │  • Companies │                               │
│   └──────────────┘  └──────────────┘                               │
│                                                                       │
│   ┌──────────────────────────────────────────────────────────────┐  │
│   │  Visualizations (Plotly/Matplotlib)                         │  │
│   │  • Resume score gauge                                        │  │
│   │  • Job match bar charts                                      │  │
│   │  • Skill distribution pie charts                             │  │
│   │  • Company recommendations                                   │  │
│   └──────────────────────────────────────────────────────────────┘  │
│                                                                       │
│   ┌──────────────────────────────────────────────────────────────┐  │
│   │  Export Options                                              │  │
│   │  • TXT Report Download                                       │  │
│   │  • CSV Job Matches                                           │  │
│   │  • JSON Results                                              │  │
│   └──────────────────────────────────────────────────────────────┘  │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘

DATA FLOW:
═════════════════════════════════════════════════════════════════════

Resume File
    │
    ├─→ Text Extraction (PyPDF2/python-docx)
    │
    ├─→ Preprocessing (Clean, Extract, Structure)
    │
    ├─→ Vectorization (Sentence-Transformers)
    │       │
    │       └─→ Resume Vector (384-dim)
    │
    ├─→ Dataset Loading (CSV)
    │       │
    │       └─→ Job Vectors (384-dim each)
    │
    ├─→ Similarity Matching
    │       │
    │       ├─→ Job Matches (Top N)
    │       ├─→ Skill Gaps
    │       ├─→ Resume Score
    │       ├─→ Feedback
    │       └─→ Company Suggestions
    │
    └─→ Streamlit UI + Visualizations + Export

FILE STRUCTURE:
═════════════════════════════════════════════════════════════════════

ai_resume_ananalyzer/
│
├── main.py                    → Streamlit UI (Layer 6)
├── mymodel.py                 → Analysis Engine (Layer 5)
├── preprocess.py              → Preprocessing (Layers 3-4)
├── dataset_sample.csv         → Job Database
├── requirements.txt           → Dependencies
├── README.md                  → Documentation
├── sample_resume.txt          → Example
├── sample_resume.docx         → Test File
├── generate_sample_resume.py  → Helper
└── results_output.txt         → Output

KEY TECHNOLOGIES:
═════════════════════════════════════════════════════════════════════

1. Text Processing:
   - PyPDF2: PDF extraction
   - python-docx: DOCX parsing
   - Regex: Text parsing

2. NLP & AI:
   - Sentence-Transformers: Embeddings
   - scikit-learn: Cosine similarity

3. Web App:
   - Streamlit: UI framework
   - Plotly: Interactive charts
   - Pandas: Data manipulation

4. Support:
   - NumPy: Numerical operations
   - Pillow: Image handling

PERFORMANCE METRICS:
═════════════════════════════════════════════════════════════════════

- Model Size: ~150MB (cached after first run)
- Processing Time: 2-5 seconds per resume
- Embedding Dimension: 384
- Max File Size: 50MB
- Supported Formats: PDF, DOCX
- Similarity Metric: Cosine (0-1 scale, displayed as 0-100%)
- Resume Score Range: 0-100

SCALABILITY:
═════════════════════════════════════════════════════════════════════

- Current: Single user, local deployment
- Can handle: Up to 10K job descriptions
- Bottleneck: Model loading time (first run)
- Optimization: Batch processing, caching, vectorization

FUTURE ENHANCEMENTS:
═════════════════════════════════════════════════════════════════════

1. Real-time job market data integration
2. LinkedIn API integration
3. Auto resume rewriting
4. Multi-language support
5. Interview preparation
6. Salary prediction
7. Mobile app
8. Cloud deployment (AWS/Azure)
9. Database integration (PostgreSQL)
10. API endpoint (FastAPI)

═════════════════════════════════════════════════════════════════════
