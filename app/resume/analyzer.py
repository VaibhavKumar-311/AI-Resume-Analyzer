import logging
from groq import Groq
from flask import current_app
from app.resume.prompts import ANALYSIS_PROMPT

logger = logging.getLogger(__name__)

def analyze_resume(resume_text, job_description):
    """
    Analyzes resume text against a job description using Groq LLM and a centralized prompt.
    """
    if not resume_text or not resume_text.strip():
        return "AI Error: Resume content is empty or unreadable."
    
    if not job_description or not job_description.strip():
        return "AI Error: Job description is empty."

    try:
        api_key = current_app.config.get("GROQ_API_KEY")
        if not api_key:
            logger.error("Groq API key missing in application config.")
            return "AI Error: Server configuration issue (missing API Key)."

        client = Groq(api_key=api_key)

        # Dynamic template injection using centralized prompt
        formatted_prompt = ANALYSIS_PROMPT.format(
            resume_text=resume_text.strip(),
            job_description=job_description.strip()
        )

        logger.info("Sending resume analysis request to Groq LLM.")
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": formatted_prompt
                }
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.2
        )

        if not chat_completion.choices or not chat_completion.choices[0].message.content:
            logger.warning("Empty response received from Groq model.")
            return "AI Error: Received empty response from AI model."

        return chat_completion.choices[0].message.content

    except Exception as e:
        logger.error(f"Error during AI Resume Analysis: {str(e)}", exc_info=True)
        return f"AI Error: Unable to complete analysis due to system error. ({str(e)})"