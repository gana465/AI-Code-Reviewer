# AI Code Reviewer

An AI-powered code review tool that automatically analyzes source code for bugs, security issues, performance problems, code quality, and best-practice improvements.

The application uses Google Gemini to provide an automated first-pass code review before human review.

## Features

- Source code file upload
- Automatic programming language detection
- AI-powered code analysis using Google Gemini
- Bug detection
- Security issue identification
- Performance improvement suggestions
- Code quality analysis
- Best-practice recommendations
- Overall code review score
- Review report generation
- Review report download
- Interactive Streamlit interface

## Tech Stack

- Python 3.11
- Streamlit
- Google Gemini API
- Google GenAI Python SDK
- ReportLab
- python-dotenv

## Project Structure

```text
AI-CODE-REVIEWER/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── reviewer/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── formatter.py
│   ├── llm.py
│   └── prompt.py
│
├── utils/
│   ├── __init__.py
│   ├── file_loader.py
│   ├── language_detector.py
│   └── report_generator.py
│
├── static/
│   └── style.css
│
└── reports/
    └── .gitkeep