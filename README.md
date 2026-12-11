# AI Coding Mentor Guide

**Internship Task:** AI-LT-005  
**Student Code:** DAS016486  
**Domain:** Learning & Training Platforms Mentorship

## Project overview
A beginner-friendly Python learning assistant with a Flask web interface. It explains Python code structure, detects selected common issues, suggests improvements, teaches concepts, creates practice questions and records learning progress in JSON.

## Features
- Code explanation using Python's `ast` module
- Basic syntax and code-review checks
- Code improvement suggestions
- Code quality heuristic score (0–100; educational estimate, not a formal standard)
- Seven programming concepts
- TF-IDF concept matching using scikit-learn
- Beginner, Intermediate and Advanced practice prompts
- Student progress stored in `data/student_progress.json`
- Pandas CSV export function in the mentor module

## Requirements
- Python 3.9+
- pip

## Setup (Windows PowerShell)
```powershell
cd AI_Coding_Mentor_Guide
python -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000` in your browser.

## Project structure
```text
AI_Coding_Mentor_Guide/
├── app.py
├── mentor.py
├── requirements.txt
├── README.md
├── data/
│   └── student_progress.json   (created automatically)
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── learn.html
│   ├── practice.html
│   └── progress.html
└── static/
    └── style.css
```

## Important limitations
This is an educational prototype, not a full AI code-execution or security-analysis service. It parses Python syntax and checks a limited set of patterns. A successful review does not prove that code is logically correct. The quality score is a simple heuristic. Do not paste passwords, API keys, or private code.

## Internship alignment
The project implements the core ideas in the AI-LT-005 brief: concept learning, code explanation, error detection, practice generation, improvement suggestions, session/progress tracking and reporting support. It uses Python, NLP-style TF-IDF matching, Pandas, scikit-learn, AST code analysis and JSON storage. NLTK/spaCy are not mandatory in this implementation; they can be added as an extension for richer natural-language processing.
=======
# AI_Coding_Mentor_Guide
>>>>>>> d2ad7112c56674c5be28dfe70efa2e5eaea207b2
