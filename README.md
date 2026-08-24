# AI Code Reviewer

AI Code Reviewer is a web-based application that uses Google Gemini AI to automatically analyze source code and provide intelligent feedback. The system helps developers identify bugs, improve code quality, optimize performance, and follow coding best practices through AI-powered code reviews.

---

## Features

- Automatic programming language detection
- AI-powered code review using Google Gemini
- Bug and error detection
- Security vulnerability analysis
- Performance optimization suggestions
- Code quality assessment
- Best practice recommendations
- Professional web interface
- File upload and code preview
- Downloadable review reports
- Supports multiple programming languages

---

## Supported Languages

- Python (.py)
- Java (.java)
- C (.c)
- C++ (.cpp)
- JavaScript (.js)
- HTML (.html)
- CSS (.css)

---

## Technology Stack

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Flask
- Python

### AI Model
- Google Gemini API

---

## Project Structure

```text
AI-CODE-REVIEWER/
│
├── app.py
│
├── reviewer/
│   ├── analyzer.py
│   ├── formatter.py
│   ├── llm.py
│   └── prompt.py
│
├── utils/
│   ├── file_loader.py
│   ├── language_detector.py
│   └── report_generator.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── .env
├── requirements.txt
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/AI-Code-Reviewer.git

cd AI-Code-Reviewer
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Gemini API

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

Get your API key from Google AI Studio.

---

## Run the Application

```bash
python app.py
```

Application will run on:

```text
http://127.0.0.1:5000
```

---

## Workflow

1. Upload a source code file.
2. System detects the programming language.
3. Source code is processed by the Flask backend.
4. A structured prompt is generated.
5. Gemini AI analyzes the code.
6. Review report is generated.
7. Results are displayed on the interface.
8. User can download the review report.

---

## Sample Review Output

### Summary
Provides an overview of the uploaded code.

### Bugs and Errors
Identifies logical and coding mistakes.

### Security Issues
Highlights possible vulnerabilities.

### Performance Improvements
Suggests optimization opportunities.

### Code Quality
Evaluates readability and maintainability.

### Recommendations
Provides best practice suggestions.

### Improved Code
Generates a better version of the code when applicable.

---

## Advantages

- Faster than manual code reviews
- Easy to use
- Supports multiple programming languages
- AI-powered analysis
- Improves software quality
- Helps developers learn coding best practices
- Professional and responsive interface

---

## Future Enhancements

- GitHub Integration
- VS Code Extension
- Multi-file Project Analysis
- Team Collaboration Features
- Real-Time Code Review
- Local LLM Support (Ollama)
- Issue Severity Classification
- AI-Powered Code Refactoring

---
