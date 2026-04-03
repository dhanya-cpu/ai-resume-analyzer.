# 🚀 SETUP GUIDE - AI Resume Analyzer

## System Requirements
- **OS**: Windows 10/11, macOS, or Linux
- **Python**: 3.8 or higher
- **RAM**: Minimum 2GB (4GB+ recommended)
- **Disk Space**: ~500MB for dependencies
- **Internet**: Required for first-time model download (~150MB)

## Step-by-Step Installation

### Option 1: Quick Setup (Windows)
Simply run the batch script:
```bash
run.bat
```
This will automatically:
1. Create virtual environment
2. Install all dependencies
3. Generate sample resume
4. Start the application

### Option 2: Quick Setup (macOS/Linux)
```bash
chmod +x run.sh
./run.sh
```

### Option 3: Manual Setup

#### Step 1: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate.bat

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```
⏱️ This may take 2-3 minutes on first run.

#### Step 3: Generate Sample Resume
```bash
python generate_sample_resume.py
```

#### Step 4: Run the Application
```bash
streamlit run main.py
```

The app will open automatically at: **http://localhost:8501**

## Troubleshooting

### Python Not Found
```bash
# Install Python from: https://www.python.org/downloads/
# Make sure to check "Add Python to PATH" during installation
```

### Permission Denied Error (Linux/Mac)
```bash
chmod +x run.sh
chmod +x generate_sample_resume.py
```

### ModuleNotFoundError
```bash
# Make sure virtual environment is activated
# Windows: venv\Scripts\activate.bat
# Linux/Mac: source venv/bin/activate

# Then reinstall dependencies
pip install -r requirements.txt
```

### Model Download Failed
- First run downloads ~150MB embedding model
- Ensure stable internet connection
- Model is cached after first successful download

### Port Already in Use
```bash
# Streamlit runs on port 8501 by default
# If port 8501 is already in use:
streamlit run main.py --server.port 8502
```

### Insufficient Memory
- Close other applications
- Ensure at least 2GB RAM available
- Consider using a lighter model (edit mymodel.py)

## File Descriptions

| File | Purpose |
|------|---------|
| `main.py` | Streamlit web interface - START HERE |
| `mymodel.py` | AI analysis engine (embeddings, matching) |
| `preprocess.py` | Resume parsing and text preprocessing |
| `dataset_sample.csv` | Sample job descriptions database |
| `requirements.txt` | Python dependencies |
| `run.bat` | Windows quick start script |
| `run.sh` | Unix/Mac quick start script |
| `generate_sample_resume.py` | Creates test resume in DOCX format |
| `sample_resume.txt` | Example resume text |
| `sample_resume.docx` | Generated test resume |
| `README.md` | Project documentation |
| `ARCHITECTURE.md` | System architecture details |
| `results_output.txt` | Sample output template |

## Testing the System

### Test 1: Check Installation
```bash
python -c "import streamlit; import torch; print('✅ All imports successful')"
```

### Test 2: Test Preprocessing
```bash
python
>>> from preprocess import preprocess_resume
>>> data = preprocess_resume('sample_resume.docx')
>>> print(f"Skills found: {len(data['skills'])}")
```

### Test 3: Test AI Model
```bash
python
>>> from mymodel import ResumeAnalyzer
>>> analyzer = ResumeAnalyzer()
>>> print("✅ Model loaded successfully")
```

### Test 4: Run Full Application
```bash
streamlit run main.py
```
- Open http://localhost:8501
- Upload `sample_resume.docx`
- View the analysis

## Using Your Own Resume

### Supported Formats
- ✅ PDF (.pdf)
- ✅ DOCX (.docx)
- ❌ DOC (old format not recommended)
- ❌ TXT (use DOCX instead)

### Best Practices
1. Use standard formatting
2. Include clear section headers (Experience, Skills, Education)
3. List skills using common terminology
4. Avoid special characters and images
5. Keep resume comprehensive (500+ characters)

## Customization

### Add More Jobs
Edit `dataset_sample.csv`:
```csv
job_title,company,description,required_skills
[Your Job],[Your Company],[Description],[Skills]
```

### Modify Skills Dictionary
Edit `preprocess.py`:
```python
technical_skills = {
    # Add your skills here
    'YourSkill', 'Another Skill', ...
}
```

### Adjust Score Weights
Edit `mymodel.py` → `analyze_resume_score()` function:
```python
skills_score = min(skills_count * 5, 30)  # Modify multiplier
```

## Performance Tips

### First Run
- Model download takes ~2-3 minutes
- Model is cached for faster subsequent runs

### Faster Startup
- Use lightweight model (already configured)
- Close unnecessary applications
- Ensure sufficient disk space

### Memory Optimization
- Avoid opening multiple browser tabs
- Close other applications using RAM
- Use on machine with 4GB+ RAM

## Deployment

### Local Network Access
```bash
streamlit run main.py --server.address 0.0.0.0
# Access from other machines at: http://your-ip:8501
```

### Streamlit Cloud (Free)
1. Push code to GitHub
2. Connect to Streamlit Cloud
3. Deploy in 1 click
4. Access from anywhere

### Docker Deployment
```bash
# Create Dockerfile and docker-compose.yml
docker build -t resume-analyzer .
docker run -p 8501:8501 resume-analyzer
```

## Advanced Usage

### Command Line Arguments
```bash
# Change port
streamlit run main.py --server.port 9000

# Disable browser opening
streamlit run main.py --server.headless true

# Run in development mode
streamlit run main.py --logger.level=debug
```

### API Development
To expose endpoints, see `example_api.py` (can be added):
```bash
pip install fastapi uvicorn
python api_server.py
```

## Updating

### Update Dependencies
```bash
pip install -r requirements.txt --upgrade
```

### Update Project
```bash
git pull origin main
pip install -r requirements.txt
```

## Uninstallation

### Remove Virtual Environment
```bash
# Windows
rmdir /s venv

# Linux/Mac
rm -rf venv
```

### Clean Cache
```bash
# Remove Streamlit cache
rm -rf ~/.streamlit/

# Remove model cache
rm -rf ~/.cache/huggingface/
```

## Support & Resources

### Documentation
- [README.md](README.md) - Full project documentation
- [ARCHITECTURE.md](ARCHITECTURE.md) - System architecture
- [sample_resume.txt](sample_resume.txt) - Example resume

### External Resources
- [Python Installation](https://www.python.org/downloads/)
- [Streamlit Docs](https://docs.streamlit.io/)
- [Sentence-Transformers](https://www.sbert.net/)
- [PyPDF2 Guide](https://pypdf2.readthedocs.io/)

### Common Issues
- **Slow processing**: Normal for first run (model download)
- **No matches**: Check resume has enough content
- **Import errors**: Reinstall requirements: `pip install -r requirements.txt`

## Next Steps

After successful installation:

1. ✅ Run `streamlit run main.py`
2. ✅ Upload `sample_resume.docx`
3. ✅ View analysis results
4. ✅ Try with your own resume
5. ✅ Customize job database
6. ✅ Share results with others

## Quick Commands Reference

```bash
# Activate virtual environment
Windows:  venv\Scripts\activate.bat
Linux/Mac: source venv/bin/activate

# Install/Update dependencies
pip install -r requirements.txt

# Run Streamlit app
streamlit run main.py

# Generate sample resume
python generate_sample_resume.py

# Test imports
python -c "import streamlit; print('OK')"

# View installed packages
pip list

# Deactivate virtual environment
deactivate
```

---

🎉 **Ready to analyze resumes!**

For questions or issues, check the troubleshooting section above.

**Happy analyzing! 🚀**
