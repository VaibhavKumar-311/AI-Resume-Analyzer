# AI Resume Analyzer Pro

AI Resume Analyzer Pro is a full-stack AI-powered web application that helps job seekers optimize their resumes according to specific job descriptions.

The application analyzes uploaded resumes using AI, calculates an ATS (Applicant Tracking System) compatibility score, identifies missing skills, generates improvement suggestions, creates interview questions, and allows users to download a complete PDF report.

---

# Features

- Secure Authentication System
- Resume Upload Support (PDF & DOCX)
- AI-Powered Resume Analysis
- Dynamic ATS Compatibility Score
- Skill Gap Detection
- Resume Improvement Suggestions
- AI-Generated Interview Questions
- PDF Report Download
- Responsive Modern UI
- Glassmorphism Design
- Modular Flask Architecture

---

# Tech Stack

## Backend
- Python
- Flask
- Flask-SQLAlchemy
- Flask-Login

## Frontend
- HTML5
- CSS3
- Bootstrap 5
- JavaScript

## Database
- SQLite

## AI Integration
- Groq API
- Llama 3.3 70B Model

## PDF Generation
- ReportLab

---

# Project Structure

```bash
AI-Resume-Analyzer/
│
├── app/
│   ├── auth/
│   ├── resume/
│   ├── static/
│   ├── templates/
│   │
│   ├── __init__.py
│
├── instance/
│
├── .env
├── app.py
├── config.py
├── requirements.txt
├── README.md