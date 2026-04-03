"""
AI Resume Analyzer - Main Application
Streamlit-based UI for resume analysis
Pipeline: Upload → Extract → Preprocess → Embed → Analyze → Output
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path
import os
import json
from datetime import datetime

# Import custom modules
from preprocess import preprocess_resume
from mymodel import ResumeAnalyzer

# Page configuration
st.set_page_config(
    page_title="🤖 AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Modern Custom CSS with Pink Theme
st.markdown("""
    <style>
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    html, body, [data-testid="stAppViewContainer"] {
        background-color: #fce4ec !important;
        color: #4a4a4a !important;
    }
    
    /* Streamlit Header */
    [data-testid="stHeader"] {
        background: linear-gradient(135deg, #ec407a 0%, #c2185b 100%) !important;
    }
    
    /* Streamlit Toolbar */
    [data-testid="stToolbar"] {
        background: linear-gradient(135deg, #ec407a 0%, #c2185b 100%) !important;
    }
    
    /* Top Section */
    header {
        background: linear-gradient(135deg, #ec407a 0%, #c2185b 100%) !important;
    }
    
    /* Horizontal Menu Area */
    [data-testid="stDecoration"] {
        background: linear-gradient(135deg, #ec407a 0%, #c2185b 100%) !important;
    }
    
    .main {
        padding: 2.5rem;
        background: linear-gradient(135deg, #fce4ec 0%, #f8bbd0 100%);
        min-height: 100vh;
        color: #3d3d3d;
    }
    
    /* Header Styling */
    .header-main {
        background: linear-gradient(135deg, #ec407a 0%, #c2185b 100%);
        color: #f5f5f5;
        padding: 2.5rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(236, 64, 122, 0.4);
        text-align: center;
    }
    
    .header-main h1 {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        font-weight: 800;
        letter-spacing: -0.5px;
        color: #f5f5f5;
    }
    
    .header-main p {
        font-size: 1.1rem;
        opacity: 0.95;
        font-weight: 300;
        color: #fce4ec;
    }
    
    /* Card Styling */
    .metric-card {
        background: #fff0f5;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 0.8rem 0;
        box-shadow: 0 4px 15px rgba(236, 64, 122, 0.15);
        border-left: 4px solid #ec407a;
        transition: all 0.3s ease;
        color: #3d3d3d;
    }
    
    .metric-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(236, 64, 122, 0.25);
        border-left-color: #c2185b;
        background: #ffe0f0;
    }
    
    /* Info Box */
    .info-box {
        background: rgba(236, 64, 122, 0.1);
        border-left: 4px solid #ec407a;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        color: #4a4a4a;
    }
    
    /* Skill Badges */
    .skill-badge {
        background: linear-gradient(135deg, #ec407a 0%, #c2185b 100%);
        color: #f5f5f5;
        padding: 0.6rem 1.2rem;
        border-radius: 25px;
        margin: 0.4rem 0.4rem 0.4rem 0;
        display: inline-block;
        font-weight: 500;
        font-size: 0.95rem;
        box-shadow: 0 3px 10px rgba(236, 64, 122, 0.35);
        transition: all 0.3s ease;
    }
    
    .skill-badge:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(236, 64, 122, 0.5);
    }
    
    /* Section Headers */
    .section-header {
        color: #c2185b;
        font-size: 1.8rem;
        font-weight: 700;
        margin: 2rem 0 1rem 0;
        padding-bottom: 1rem;
        border-bottom: 3px solid #ec407a;
        display: inline-block;
    }
    
    /* Button Styling */
    .stButton > button {
        background: linear-gradient(135deg, #ec407a 0%, #c2185b 100%);
        color: #f5f5f5;
        border: none;
        border-radius: 8px;
        padding: 0.8rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(236, 64, 122, 0.35);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(236, 64, 122, 0.5);
    }
    
    /* Metric Display */
    .metric-display {
        background: linear-gradient(135deg, #ec407a 0%, #c2185b 100%);
        color: #f5f5f5;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 8px 20px rgba(236, 64, 122, 0.35);
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 800;
        margin: 0.5rem 0;
        color: #f5f5f5;
    }
    
    .metric-label {
        font-size: 0.95rem;
        opacity: 0.95;
        font-weight: 500;
        color: #fce4ec;
    }
    
    /* Card Container */
    .card-container {
        background: #fff0f5;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(236, 64, 122, 0.15);
        margin-bottom: 1.5rem;
        color: #3d3d3d;
    }
    
    /* Match Item */
    .match-item {
        background: #ffe0f0;
        padding: 1.2rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        border-left: 4px solid #ec407a;
        box-shadow: 0 2px 10px rgba(236, 64, 122, 0.1);
        transition: all 0.3s ease;
        color: #3d3d3d;
    }
    
    .match-item:hover {
        transform: translateX(5px);
        box-shadow: 0 4px 15px rgba(236, 64, 122, 0.25);
        background: #ffc0de;
    }
    
    /* Expandable Section */
    .expander {
        background: #fff0f5;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(236, 64, 122, 0.1);
        color: #3d3d3d;
    }
    
    /* Tab Styling */
    .stTabs {
        background: transparent;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        background-color: #fff0f5;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(236, 64, 122, 0.1);
        padding: 0.5rem;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #ec407a 0%, #c2185b 100%);
        color: #f5f5f5;
    }
    
    /* Success/Warning/Error Messages */
    .success-message {
        background: rgba(76, 175, 80, 0.2);
        border-left: 4px solid #4caf50;
        padding: 1rem;
        border-radius: 8px;
        color: #2e7d32;
    }
    
    .warning-message {
        background: rgba(255, 193, 7, 0.2);
        border-left: 4px solid #ffc107;
        padding: 1rem;
        border-radius: 8px;
        color: #f57f17;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 2rem;
        color: #666666;
        font-size: 0.9rem;
        margin-top: 3rem;
        border-top: 1px solid #f0a0c0;
    }
    
    /* Text inputs and selects */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > select {
        background-color: #fff0f5 !important;
        color: #3d3d3d !important;
        border: 1px solid #ec407a !important;
    }
    
    /* File Uploader */
    [data-testid="stFileUploadDropzone"] {
        background: linear-gradient(135deg, #a81c52 0%, #7b1546 100%) !important;
        border: 2px dashed #ec407a !important;
    }
    
    [data-testid="stFileUploadDropzone"] > div {
        color: #f5f5f5 !important;
    }
    
    [data-testid="stFileUploaderDeleteButton"] {
        background-color: #a81c52 !important;
    }
    
    /* File uploader button */
    .stFileUploadWidget button {
        background: linear-gradient(135deg, #ec407a 0%, #c2185b 100%) !important;
        color: #f5f5f5 !important;
    }
    
    /* Upload area text */
    .uploadedFileName {
        color: #f5f5f5 !important;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #fce4ec !important;
    }
    
    [data-testid="stSidebar"] * {
        color: #3d3d3d !important;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .header-main h1 {
            font-size: 1.8rem;
        }
        .main {
            padding: 1.5rem;
        }
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar configuration
st.sidebar.title("🎯 AI Resume Analyzer")
st.sidebar.markdown("---")

# Initialize session state
if 'analyzer' not in st.session_state:
    st.session_state.analyzer = ResumeAnalyzer()

if 'resume_data' not in st.session_state:
    st.session_state.resume_data = None

if 'jobs_df' not in st.session_state:
    # Load job descriptions
    jobs_path = Path("dataset_sample.csv")
    if jobs_path.exists():
        st.session_state.jobs_df = pd.read_csv(jobs_path)
    else:
        st.session_state.jobs_df = pd.DataFrame()

# Main title with enhanced design
st.markdown("""
    <div class="header-main">
        <h1>🤖 AI-Powered Resume Analyzer</h1>
        <p>✨ Analyze Your Resume & Discover Career Opportunities ✨</p>
    </div>
""", unsafe_allow_html=True)

st.markdown("---")

# Upload Section with Better Design
st.markdown('<div class="section-header">📤 Upload Your Resume</div>', unsafe_allow_html=True)
st.markdown("")

col1, col2 = st.columns([1.5, 1])

with col1:
    st.markdown("""
    <div class="card-container">
        <h3 style="color: #667eea; margin-bottom: 1rem;">Choose Resume File</h3>
        <p style="color: #666; font-size: 0.95rem; margin-bottom: 1rem;">
            Upload your resume in PDF or DOCX format to get instant analysis
        </p>
    </div>
    """, unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "Select File",
        type=["pdf", "docx"],
        help="📄 PDF or DOCX format",
        label_visibility="collapsed"
    )

with col2:
    st.markdown("""
    <div class="info-box">
        <h4 style="color: #667eea; margin-bottom: 0.8rem;">✅ Supported Formats</h4>
        <p style="margin: 0.5rem 0; color: #555;">
            <strong>✓ PDF</strong> - Portable Document Format<br>
            <strong>✓ DOCX</strong> - Microsoft Word<br>
            <strong>✗ DOC</strong> - Use DOCX instead
        </p>
        <p style="color: #999; font-size: 0.85rem; margin-top: 1rem;">
            📌 Max: 50MB
        </p>
    </div>
    """, unsafe_allow_html=True)

# Process uploaded resume
if uploaded_file is not None:
    # Save temporarily
    temp_path = Path(f"temp_{uploaded_file.name}")
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    with st.spinner("🔄 Processing resume..."):
        # Preprocess resume
        st.session_state.resume_data = preprocess_resume(temp_path)
        
        if st.session_state.resume_data:
            st.success("✅ Resume processed successfully!")
            
            # Create tabs for different analyses
            tab1, tab2, tab3, tab4, tab5 = st.tabs([
                "📊 Summary",
                "💼 Job Matches",
                "🎓 Skill Gap",
                "💡 Feedback",
                "📈 Analytics"
            ])
            
            # ============ TAB 1: SUMMARY ============
            with tab1:
                st.markdown('<h3 style="color: #1a1a2e;">📄 Resume Summary</h3>', unsafe_allow_html=True)
                
                # Quick Stats
                col_summary1, col_summary2, col_summary3 = st.columns(3)
                
                skills = st.session_state.resume_data.get('skills', [])
                education = st.session_state.resume_data.get('education', [])
                experience = st.session_state.resume_data.get('experience', {})
                years = experience.get('years_of_experience', [])
                
                with col_summary1:
                    st.markdown(f"""
                    <div class="metric-display">
                        <div class="metric-label">🛠️ Skills Found</div>
                        <div class="metric-value">{len(skills)}</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col_summary2:
                    st.markdown(f"""
                    <div class="metric-display">
                        <div class="metric-label">🎓 Education</div>
                        <div class="metric-value">{len(education)}</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col_summary3:
                    exp_display = len(years) if years else "N/A"
                    st.markdown(f"""
                    <div class="metric-display">
                        <div class="metric-label">📅 Years Experience</div>
                        <div class="metric-value">{exp_display}</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("")
                
                # Display resume score
                st.markdown('<h4 style="color: #667eea; margin-top: 2rem; margin-bottom: 1rem;">📊 Resume Strength Score</h4>', unsafe_allow_html=True)
                analyzer = st.session_state.analyzer
                scores = analyzer.analyze_resume_score(
                    st.session_state.resume_data,
                    st.session_state.jobs_df
                )
                
                overall_score = scores['overall_score']
                
                # Create gauge chart with enhanced colors
                fig = go.Figure(go.Indicator(
                    mode="gauge+number+delta",
                    value=overall_score,
                    title={'text': "Overall Score", 'font': {'size': 20, 'color': '#1a1a2e'}},
                    number={'font': {'size': 40, 'color': '#667eea'}, 'suffix': '/100'},
                    domain={'x': [0, 1], 'y': [0, 1]},
                    gauge={
                        'axis': {'range': [None, 100], 'tickcolor': '#667eea'},
                        'bar': {'color': '#667eea'},
                        'steps': [
                            {'range': [0, 25], 'color': "#ffebee"},
                            {'range': [25, 50], 'color': "#fff8e1"},
                            {'range': [50, 75], 'color': "#e8f5e9"},
                            {'range': [75, 100], 'color': "#e3f2fd"}
                        ],
                        'threshold': {
                            'line': {'color': '#667eea', 'width': 4},
                            'thickness': 0.75,
                            'value': 80
                        }
                    }
                ))
                fig.update_layout(height=350, font=dict(family="Arial, sans-serif", size=12, color="#1a1a2e"))
                st.plotly_chart(fig, use_container_width=True)
                
                # Score breakdown with better cards
                st.markdown('<h4 style="color: #1a1a2e; margin-top: 2rem; margin-bottom: 1.5rem;">📈 Score Breakdown</h4>', unsafe_allow_html=True)
                col_score1, col_score2, col_score3, col_score4 = st.columns(4)
                
                def score_card(label, value, icon):
                    return f"""
                    <div class="card-container">
                        <div style="text-align: center;">
                            <div style="font-size: 2rem; margin-bottom: 0.5rem;">{icon}</div>
                            <div style="font-size: 1.8rem; font-weight: 700; color: #667eea;">{value:.1f}</div>
                            <div style="font-size: 0.9rem; color: #666; margin-top: 0.5rem;">{label}</div>
                        </div>
                    </div>
                    """
                
                with col_score1:
                    st.markdown(score_card("Skills", scores['skills_score'], "🛠️"), unsafe_allow_html=True)
                with col_score2:
                    st.markdown(score_card("Education", scores['education_score'], "🎓"), unsafe_allow_html=True)
                with col_score3:
                    st.markdown(score_card("Experience", scores['experience_score'], "💼"), unsafe_allow_html=True)
                with col_score4:
                    st.markdown(score_card("Content", scores['content_quality_score'], "📝"), unsafe_allow_html=True)
                
                # Extracted Information
                st.markdown('<h4 style="color: #1a1a2e; margin-top: 2rem; margin-bottom: 1.5rem;">🔍 Extracted Information</h4>', unsafe_allow_html=True)
                
                col_info1, col_info2 = st.columns(2)
                
                with col_info1:
                    st.markdown("""
                    <div class="card-container">
                        <h4 style="color: #667eea; margin-bottom: 1rem;">🛠️ Technical Skills</h4>
                    </div>
                    """, unsafe_allow_html=True)
                    skills = st.session_state.resume_data.get('skills', [])
                    if skills:
                        skill_html = "".join([f'<span class="skill-badge">{skill}</span>' for skill in skills])
                        st.markdown(skill_html, unsafe_allow_html=True)
                    else:
                        st.write("No technical skills found")
                
                with col_info2:
                    st.markdown("""
                    <div class="card-container">
                        <h4 style="color: #667eea; margin-bottom: 1rem;">🎓 Education</h4>
                    </div>
                    """, unsafe_allow_html=True)
                    education = st.session_state.resume_data.get('education', [])
                    if education:
                        for edu in education:
                            st.markdown(f'<span class="skill-badge">{edu}</span>', unsafe_allow_html=True)
                    else:
                        st.write("No education found")
            
            # ============ TAB 2: JOB MATCHES ============
            with tab2:
                st.markdown('<h3 style="color: #1a1a2e;">💼 Top Job Matches</h3>', unsafe_allow_html=True)
                st.markdown('<p style="color: #666; margin-bottom: 1.5rem;">Discover job roles that align with your skills and experience</p>', unsafe_allow_html=True)
                
                analyzer = st.session_state.analyzer
                matches = analyzer.match_jobs(
                    st.session_state.resume_data,
                    st.session_state.jobs_df
                )
                
                if matches:
                    # Display top matches
                    for idx, match in enumerate(matches[:5], 1):
                        with st.expander(
                            f"#{idx} {match['job_title']} at {match['company']} - {match['match_score']}% Match",
                            expanded=(idx == 1)
                        ):
                            col_match1, col_match2 = st.columns([2, 1])
                            
                            with col_match1:
                                st.write(f"**Company:** {match['company']}")
                                st.write(f"**Job Title:** {match['job_title']}")
                                
                                # Skill gap analysis for this job
                                skill_gap = analyzer.identify_skill_gaps(
                                    st.session_state.resume_data['skills'],
                                    match['required_skills']
                                )
                                
                                st.write(f"**Match Score:** {match['match_score']}%")
                                st.write(f"**Skill Coverage:** {skill_gap['coverage']}%")
                                
                                if skill_gap['matching_skills']:
                                    st.write("**Your Matching Skills:**")
                                    matching_skills_str = ", ".join(skill_gap['matching_skills'][:5])
                                    st.write(matching_skills_str)
                            
                            with col_match2:
                                # Score indicator
                                match_pct = match['match_score']
                                if match_pct >= 75:
                                    color = "🟢"
                                elif match_pct >= 50:
                                    color = "🟡"
                                else:
                                    color = "🔴"
                                st.metric("Compatibility", f"{color} {match_pct}%")
                
                # Visualization
                if matches:
                    st.markdown("#### 📊 Match Scores Visualization")
                    match_data = pd.DataFrame([
                        {'Job': f"{m['job_title'][:20]}...", 'Score': m['match_score']} 
                        for m in matches[:8]
                    ])
                    
                    fig = px.bar(
                        match_data,
                        x='Score',
                        y='Job',
                        orientation='h',
                        color='Score',
                        color_continuous_scale='RdYlGn',
                        range_color=[0, 100]
                    )
                    fig.update_layout(height=400)
                    st.plotly_chart(fig, use_container_width=True)
            
            # ============ TAB 3: SKILL GAP ============
            with tab3:
                st.markdown('<h3 style="color: #1a1a2e;">🎯 Skill Gap Analysis</h3>', unsafe_allow_html=True)
                st.markdown('<p style="color: #666; margin-bottom: 1.5rem;">Identify the skills you need to develop for your target roles</p>', unsafe_allow_html=True)
                
                analyzer = st.session_state.analyzer
                matches = analyzer.match_jobs(
                    st.session_state.resume_data,
                    st.session_state.jobs_df
                )
                
                if matches:
                    selected_job = st.selectbox(
                        "Select a job to analyze skill gaps:",
                        options=[f"{m['job_title']} - {m['company']}" for m in matches[:5]]
                    )
                    
                    top_match = matches[0]
                    for m in matches:
                        if m['job_title'] in selected_job:
                            top_match = m
                            break
                    
                    skill_gap = analyzer.identify_skill_gaps(
                        st.session_state.resume_data['skills'],
                        top_match['required_skills']
                    )
                    
                    col_gap1, col_gap2, col_gap3 = st.columns(3)
                    
                    with col_gap1:
                        st.metric(
                            "Skills Coverage",
                            f"{skill_gap['coverage']}%",
                            delta="Your match level"
                        )
                    
                    with col_gap2:
                        st.metric(
                            "Matching Skills",
                            len(skill_gap['matching_skills'])
                        )
                    
                    with col_gap3:
                        st.metric(
                            "Missing Skills",
                            len(skill_gap['missing_skills'])
                        )
                    
                    # Skills breakdown
                    col_skills1, col_skills2 = st.columns(2)
                    
                    with col_skills1:
                        st.markdown("#### ✅ Your Matching Skills")
                        if skill_gap['matching_skills']:
                            for skill in skill_gap['matching_skills']:
                                st.write(f"- {skill}")
                        else:
                            st.write("No matching skills")
                    
                    with col_skills2:
                        st.markdown("#### ❌ Skills You Need to Develop")
                        if skill_gap['missing_skills']:
                            for skill in skill_gap['missing_skills']:
                                st.write(f"- **{skill}** (Priority: High)")
                        else:
                            st.write("Great! All skills match!")
            
            # ============ TAB 4: FEEDBACK ============
            with tab4:
                st.markdown('<h3 style="color: #1a1a2e;">💡 AI-Generated Resume Feedback</h3>', unsafe_allow_html=True)
                st.markdown('<p style="color: #666; margin-bottom: 1.5rem;">Get actionable suggestions to improve your resume and career prospects</p>', unsafe_allow_html=True)
                
                analyzer = st.session_state.analyzer
                matches = analyzer.match_jobs(
                    st.session_state.resume_data,
                    st.session_state.jobs_df
                )
                
                feedback = analyzer.generate_llm_feedback(
                    st.session_state.resume_data,
                    matches[0] if matches else None
                )
                
                st.markdown("#### Improvement Suggestions")
                for i, suggestion in enumerate(feedback, 1):
                    st.write(f"{i}. {suggestion}")
                
                st.markdown("#### 🚀 Next Steps")
                st.info("""
                1. **High Priority:** Add missing technical skills to your resume
                2. **Medium Priority:** Enhance your project descriptions with metrics
                3. **Low Priority:** Optimize resume formatting and readability
                4. **Ongoing:** Keep learning in-demand technologies
                """)
            
            # ============ TAB 5: ANALYTICS ============
            with tab5:
                st.markdown('<h3 style="color: #1a1a2e;">📈 Career Analytics</h3>', unsafe_allow_html=True)
                st.markdown('<p style="color: #666; margin-bottom: 1.5rem;">Explore companies and career opportunities aligned with your profile</p>', unsafe_allow_html=True)
                
                analyzer = st.session_state.analyzer
                companies = analyzer.suggest_companies(
                    st.session_state.resume_data,
                    st.session_state.jobs_df
                )
                
                if companies:
                    st.markdown("#### 🏢 Top Company Recommendations")
                    
                    company_data = pd.DataFrame([
                        {
                            'Company': c['company'],
                            'Skill Match': c['skill_match'],
                            'Role': c['job_title']
                        }
                        for c in companies
                    ])
                    
                    fig = px.bar(
                        company_data,
                        x='Company',
                        y='Skill Match',
                        hover_data=['Role'],
                        color='Skill Match',
                        color_continuous_scale='Blues'
                    )
                    fig.update_layout(height=400)
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Table view
                    st.markdown("#### Company Details")
                    st.dataframe(company_data, use_container_width=True)
                
                # Skill distribution
                st.markdown("#### 📊 Your Skill Categories")
                all_skills = st.session_state.resume_data.get('skills', [])
                
                if all_skills:
                    skill_categories = {
                        'Programming': ['Python', 'Java', 'JavaScript', 'C++', 'C#', 'Go', 'Rust', 'TypeScript'],
                        'Data/ML': ['Machine Learning', 'Deep Learning', 'NLP', 'Data Analysis', 'Data Science'],
                        'Cloud': ['AWS', 'Azure', 'GCP', 'Kubernetes', 'Docker'],
                        'Databases': ['SQL', 'MongoDB', 'PostgreSQL', 'MySQL', 'Redis'],
                        'Other': []
                    }
                    
                    category_counts = {cat: 0 for cat in skill_categories}
                    for skill in all_skills:
                        found = False
                        for cat, keywords in skill_categories.items():
                            if any(kw in skill for kw in keywords):
                                category_counts[cat] += 1
                                found = True
                                break
                        if not found:
                            category_counts['Other'] += 1
                    
                    category_counts = {k: v for k, v in category_counts.items() if v > 0}
                    
                    if category_counts:
                        fig = px.pie(
                            values=list(category_counts.values()),
                            names=list(category_counts.keys()),
                            title="Skill Distribution by Category"
                        )
                        fig.update_layout(height=400)
                        st.plotly_chart(fig, use_container_width=True)
            
            
            # Download Section with Better Styling
            st.markdown("---")
            st.markdown('<h3 style="color: #1a1a2e;">📥 Download Your Analysis</h3>', unsafe_allow_html=True)
            st.markdown('<p style="color: #666; margin-bottom: 1.5rem;">Export your resume analysis for future reference</p>', unsafe_allow_html=True)
            
            # Generate results summary
            results_summary = f"""
AI RESUME ANALYZER - ANALYSIS REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

=== RESUME SUMMARY ===
Skills Found: {len(st.session_state.resume_data.get('skills', []))}
Education: {len(st.session_state.resume_data.get('education', []))}
Experience: {len(st.session_state.resume_data.get('experience', {}).get('years_of_experience', []))} years

=== TOP SKILLS ===
{chr(10).join(st.session_state.resume_data.get('skills', [])[:10])}

=== RESUME SCORE ===
Overall Score: {scores['overall_score']}/100
Skills Score: {scores['skills_score']}/30
Education Score: {scores['education_score']}/20
Experience Score: {scores['experience_score']}/30
Content Quality: {scores['content_quality_score']}/20

=== TOP JOB MATCHES ===
"""
            
            matches = st.session_state.analyzer.match_jobs(
                st.session_state.resume_data,
                st.session_state.jobs_df
            )
            
            for i, match in enumerate(matches[:5], 1):
                results_summary += f"\n{i}. {match['job_title']} at {match['company']} - {match['match_score']}% match"
            
            # Download button
            col_download1, col_download2 = st.columns(2)
            
            with col_download1:
                st.download_button(
                    label="📄 Download Report (TXT)",
                    data=results_summary,
                    file_name="resume_analysis_report.txt",
                    mime="text/plain"
                )
            
            with col_download2:
                st.download_button(
                    label="📊 Download Matches (CSV)",
                    data=pd.DataFrame(matches[:5]).to_csv(index=False),
                    file_name="top_job_matches.csv",
                    mime="text/csv"
                )
            
            # Save results to file
            with open("results_output.txt", "w") as f:
                f.write(results_summary)
            
            st.success("✅ Results saved to results_output.txt")
        
        else:
            st.error("❌ Failed to process resume. Please check the file format.")
        
        # Clean up temp file
        if temp_path.exists():
            os.remove(temp_path)

else:
    # Clean landing - minimal content
    pass

# Enhanced Footer
st.markdown("---")
st.markdown("""
<div class="footer">
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 2rem; border-radius: 10px; text-align: center;">
        <h3 style="margin-bottom: 0.5rem;">🤖 AI Resume Analyzer</h3>
        <p style="margin: 0.5rem 0; opacity: 0.9;">Your Personal Career Intelligence Platform</p>
        <p style="margin-top: 1rem; font-size: 0.85rem; opacity: 0.8;">
            Powered by Advanced NLP & Machine Learning • Streamlit • Sentence-Transformers
        </p>
        <p style="margin-top: 1.5rem; color: #fff; font-weight: 600;">
            Transform Your Resume Into Opportunities 🚀
        </p>
    </div>
</div>
""", unsafe_allow_html=True)
