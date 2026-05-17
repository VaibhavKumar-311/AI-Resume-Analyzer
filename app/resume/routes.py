import os
import re
import logging
from flask import (
    Blueprint,
    render_template,
    request,
    send_file,
    flash,
    redirect,
    url_for
)
from flask_login import login_required

from .parser import (
    extract_text_from_pdf,
    extract_text_from_docx
)
from .analyzer import (
    analyze_resume
)
from .interview_generator import (
    generate_questions
)
from .pdf_generator import (
    create_pdf_report
)

logger = logging.getLogger(__name__)

resume_bp = Blueprint("resume", __name__)

# Allowed extensions
ALLOWED_EXTENSIONS = {'.pdf', '.docx'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB limit

def allowed_file(filename):
    _, ext = os.path.splitext(filename.lower())
    return ext in ALLOWED_EXTENSIONS

@resume_bp.route("/")
def home():
    return render_template("index.html")

@resume_bp.route("/dashboard", methods=["GET", "POST"])
@login_required
def dashboard():
    analysis = None
    questions = None
    ats_score = None

    if request.method == "POST":
        # 1. Validation: check if file exists in request
        if 'resume' not in request.files:
            flash("Error: No file uploaded.", "warning")
            return redirect(request.url)

        file = request.files["resume"]
        job_description = request.form.get("job_description", "").strip()

        # 2. Validation: check if filename is empty
        if file.filename == '':
            flash("Error: No file selected.", "warning")
            return redirect(request.url)

        # 3. Validation: Check job description
        if not job_description:
            flash("Error: Job description cannot be empty.", "warning")
            return redirect(request.url)

        # 4. Validation: Check file extension
        if not allowed_file(file.filename):
            flash("Error: Unsupported file format. Please upload PDF or DOCX.", "warning")
            return redirect(request.url)

        # 5. Validation: Check file size (5MB limit)
        try:
            file.seek(0, os.SEEK_END)
            file_size = file.tell()
            file.seek(0)  # Reset file pointer
            if file_size > MAX_FILE_SIZE:
                flash("Error: File size exceeds the 5MB limit.", "warning")
                return redirect(request.url)
        except Exception as e:
            logger.error(f"Error checking file size: {str(e)}")
            flash("Error: Failed to process file properties.", "warning")
            return redirect(request.url)

        filename = file.filename.lower()
        resume_text = ""

        # 6. Parse File Safely
        try:
            if filename.endswith(".pdf"):
                resume_text = extract_text_from_pdf(file)
            elif filename.endswith(".docx"):
                resume_text = extract_text_from_docx(file)
        except Exception as e:
            logger.error(f"Failed to extract text from {filename}: {str(e)}", exc_info=True)
            flash("Error: Failed to read resume file. Make sure it is not corrupted.", "danger")
            return redirect(request.url)

        if not resume_text or not resume_text.strip():
            flash("Error: Could not extract any readable text from your resume. Ensure it is not empty or scanned.", "warning")
            return redirect(request.url)

        # 7. AI Analysis
        analysis = analyze_resume(resume_text, job_description)
        
        # Extract skills for interview generation dynamically if possible, or fallback gracefully
        # Let's see if we can find missing skills in the analysis to pass them dynamically
        missing_skills = "None specified"
        skills_match = re.search(r'(?:Missing Skills:)(.*?)(?:\n\n|\n[A-Za-z]|$)', analysis, re.DOTALL | re.IGNORECASE)
        if skills_match:
            missing_skills = skills_match.group(1).strip()

        # Generate interview questions using parsed missing skills
        questions = generate_questions(resume_text, missing_skills)

        # 8. ATS Score Parsing
        score_match = re.search(r'(\d+)%', analysis)
        if score_match:
            ats_score = score_match.group(1) + "%"
        else:
            ats_score = "75%"  # Fallback ATS score

    return render_template(
        "dashboard.html",
        analysis=analysis,
        questions=questions,
        ats_score=ats_score
    )

@resume_bp.route("/download-report", methods=["POST"])
@login_required
def download_report():
    analysis = request.form.get("analysis", "")
    questions = request.form.get("questions", "")

    if not analysis or not questions:
        flash("Error: No analysis data to download.", "warning")
        return redirect(url_for("resume.dashboard"))

    # Put temporary file under instances or absolute system temp
    base_dir = os.path.abspath(os.path.dirname(__file__))
    pdf_path = os.path.join(base_dir, "resume_report.pdf")

    try:
        create_pdf_report(pdf_path, analysis, questions)
        return send_file(pdf_path, as_attachment=True)
    except Exception as e:
        logger.error(f"Error generating PDF report: {str(e)}", exc_info=True)
        flash("Error: Failed to generate PDF report.", "danger")
        return redirect(url_for("resume.dashboard"))